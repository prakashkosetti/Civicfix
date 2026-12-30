import csv
from django.contrib import messages
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.core.paginator import Paginator
from django.db.models import Count, Q
from django.http import HttpResponse
from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_POST
from .forms import ComplaintForm, UpdateForm
from .models import Complaint, Category, STATUS

def counts():
    return [(label, Complaint.objects.filter(status=key).count()) for key, label in STATUS]

def home(request):
    return render(request, "home.html", {"counts": counts(), "latest": Complaint.objects.order_by("-created_at")[:3]})

def about(request):
    return render(request, "about.html")

def register(request):
    form = UserCreationForm(request.POST or None)
    if form.is_valid():
        login(request, form.save())
        return redirect("home")
    return render(request, "form.html", {"form": form, "heading": "Create account", "action": "Create account"})

@login_required
def listing(request, mine=False):
    items = Complaint.objects.annotate(votes=Count("supporters")).order_by("-created_at")
    if mine:
        items = items.filter(user=request.user)
    q, status, cat = (request.GET.get(k, "") for k in ("q", "status", "category"))
    if q:
        items = items.filter(Q(title__icontains=q) | Q(location__icontains=q))
    if status:
        items = items.filter(status=status)
    if cat.isdigit():
        items = items.filter(category_id=cat)
    params = request.GET.copy()
    params.pop("page", None)
    return render(request, "list.html", {"page": Paginator(items, 6).get_page(request.GET.get("page")),
        "mine": mine, "q": q, "status": status, "cat": cat, "statuses": STATUS,
        "categories": Category.objects.all(), "params": params.urlencode()})

@login_required
def edit(request, pk=None):
    item = get_object_or_404(Complaint, pk=pk, user=request.user, status="pending") if pk else None
    form = ComplaintForm(request.POST or None, request.FILES or None, instance=item)
    if form.is_valid():
        c = form.save(commit=False)
        c.user = request.user
        c.save()
        messages.success(request, "Complaint saved.")
        return redirect("detail", c.pk)
    return render(request, "form.html", {"form": form, "heading": "Edit complaint" if pk else "Report a problem", "action": "Save complaint", "show_map": True})

@login_required
def detail(request, pk):
    c = get_object_or_404(Complaint, pk=pk)
    form = UpdateForm(request.POST or None, initial={"status": c.status})
    if request.method == "POST" and request.user.is_staff and form.is_valid():
        u = form.save(commit=False)
        u.complaint, u.by = c, request.user
        u.save()
        c.status = u.status
        c.save()
        messages.success(request, "Status updated.")
        return redirect("detail", pk)
    return render(request, "detail.html", {"c": c, "form": form})

@login_required
@require_POST
def support(request, pk):
    c = get_object_or_404(Complaint, pk=pk)
    if c.supporters.filter(pk=request.user.pk).exists():
        c.supporters.remove(request.user)
    else:
        c.supporters.add(request.user)
    return redirect("detail", pk)

@login_required
def delete(request, pk):
    c = get_object_or_404(Complaint, pk=pk, user=request.user, status="pending")
    if request.method == "POST":
        c.delete()
        messages.success(request, "Complaint deleted.")
        return redirect("mine")
    return render(request, "delete.html", {"c": c})

@staff_member_required(login_url="login")
def dashboard(request):
    points = list(Complaint.objects.exclude(latitude=None).exclude(longitude=None).values("title","latitude","longitude"))
    return render(request, "dashboard.html", {"counts": counts(), "points": points,
        "categories": Category.objects.annotate(n=Count("complaint")), "total": Complaint.objects.count() or 1})

@staff_member_required(login_url="login")
def export(request):
    response = HttpResponse(content_type="text/csv")
    response["Content-Disposition"] = "attachment; filename=complaints.csv"
    out = csv.writer(response)
    out.writerow(["ID","Title","Category","Location","Priority","Status"])
    safe = lambda s: "'" + s if s.startswith(("=","+","-","@")) else s
    for c in Complaint.objects.all():
        out.writerow([c.pk, safe(c.title), c.category, safe(c.location), c.priority, c.status])
    return response
