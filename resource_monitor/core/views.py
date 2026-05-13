import psutil
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Resource

@login_required
def dashboard(request):
    cpu_usage = psutil.cpu_percent(interval=0.1)
    ram = psutil.virtual_memory()
    disk = psutil.disk_usage('/')

    system_stats = {
        'cpu': cpu_usage,
        'ram_percent': ram.percent,
        'ram_used': round(ram.used / (1024**3), 2),
        'ram_total': round(ram.total / (1024**3), 2),
        'disk_percent': disk.percent,
        'disk_free': round(disk.free / (1024**3), 2),
    }

    db_resources = Resource.objects.filter(owner=request.user).order_by('-created_at')
    return render(request, 'core/dashboard.html', {
        'resources': db_resources,
        'stats': system_stats
    })

@login_required
def capture_metrics(request):
    cpu = psutil.cpu_percent()
    ram = psutil.virtual_memory().percent
    
    def get_status(val):
        if val > 90: return 'Critical'
        if val > 75: return 'Warning'
        return 'Healthy'

    Resource.objects.create(
        name="System CPU", 
        resource_type="Snapshot", 
        usage_percent=cpu, 
        status=get_status(cpu), 
        owner=request.user
    )
    Resource.objects.create(
        name="System RAM", 
        resource_type="Snapshot", 
        usage_percent=ram, 
        status=get_status(ram), 
        owner=request.user
    )
    
    return redirect('dashboard')

@login_required
def add_resource(request):
    if request.method == "POST":
        Resource.objects.create(
            name=request.POST.get('name'),
            resource_type=request.POST.get('type'),
            usage_percent=request.POST.get('usage', 0),
            status=request.POST.get('status', 'Healthy'),
            owner=request.user
        )
        return redirect('dashboard')
    return render(request, 'core/resource_form.html')

@login_required
def delete_resource(request, pk):
    resource = get_object_or_404(Resource, pk=pk, owner=request.user)
    resource.delete()
    return redirect('dashboard')