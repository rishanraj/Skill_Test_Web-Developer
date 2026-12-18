from datetime import date
from django.shortcuts import render, get_object_or_404, redirect
from .models import Notice, Department
from .forms import NoticeForm

def notice_list(request):
    # TODO (Q6a): Filter by ?dept=<slug>. Unknown or absent slug must show full list.
    # TODO (Q6b): Anonymous visitors see only publish_date <= today; staff see everything.
    notices = Notice.objects.all().order_by('-created_at')

    dept_slug = request.GET.get('dept', '').strip()
    if dept_slug and Department.notices.filter(slug = dept_slug).exists():
        notices = notices.filter(department__slug = dept_slug)
    return render(request, 'noticeboard/notice_list.html', {'notices': notices})

def get_visible_notices(user):
    qs = Notice.objects.select_related('department').all()
    if not (user.is_authenticated and user.is_staff):
        qs = qs.filter(publish_date__lte = date.today())
    return qs

def notice_detail(request, pk):
    # TODO (Q6b): Enforce the same visibility rule so anonymous users cannot guess a future notice URL.
    notice = get_object_or_404(get_visible_notices(request.user), pk=pk)
    return render(request, 'noticeboard/notice_detail.html', {'notice': notice})

def notice_create(request):
    if request.method == 'POST':
        form = NoticeForm(request.POST, request.FILES)
        if form.is_valid():
            notice = form.save()
            return redirect('notice_detail', pk=notice.pk)
    else:
        form = NoticeForm()
    return render(request, 'noticeboard/notice_form.html', {'form': form})

# Deliberately defective function for Q7 debugging practice
def recent_notices(request):
    qs = Notice.objects.select_related('department').order_by('-published_date')
    if not (request.user.is_authenticated and request.user.is_staff):
        qs = qs.filter(published_date__lte=date.today())
    return qs[:5]
