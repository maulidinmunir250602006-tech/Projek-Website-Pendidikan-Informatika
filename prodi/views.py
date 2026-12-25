from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login as auth_login
from .models import StatistikDosen, Berita, KaryaMahasiswa, MataKuliah

def register(request):
    if request.user.is_authenticated:
        return redirect('home')
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            auth_login(request, user)
            return redirect('home')
    else:
        form = UserCreationForm()
    return render(request, 'prodi/register.html', {'form': form})

@login_required
def home(request):
    statistik = StatistikDosen.objects.first()
    berita_terbaru = Berita.objects.all()[:6]
    karya_list = KaryaMahasiswa.objects.all()[:6]
    kurikulum = MataKuliah.objects.all()

    context = {
        'statistik': statistik,
        'berita_terbaru': berita_terbaru,
        'karya_list': karya_list,
        'kurikulum': kurikulum,
    }
    return render(request, 'prodi/home.html', context)

@login_required
def berita_detail(request, slug):
    berita = get_object_or_404(Berita, slug=slug)
    return render(request, 'prodi/berita_detail.html', {'berita': berita})
