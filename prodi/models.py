from django.db import models

class StatistikDosen(models.Model):
    asisten_ahli = models.PositiveIntegerField(default=8)
    lektor = models.PositiveIntegerField(default=15)
    lektor_kepala = models.PositiveIntegerField(default=1)
    profesor = models.PositiveIntegerField(default=0)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name_plural = "Statistik Dosen"

    def __str__(self):
        return f"Update terakhir: {self.updated_at.strftime('%d %b %Y')}"


class Berita(models.Model):
    judul = models.CharField(max_length=255)
    slug = models.SlugField(unique=True)
    ringkasan = models.TextField()
    isi = models.TextField()
    gambar = models.ImageField(upload_to='berita/', blank=True, null=True)
    kategori = models.CharField(max_length=100, default='Akademik')
    tanggal_publikasi = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-tanggal_publikasi']
        verbose_name_plural = "Berita"

    def __str__(self):
        return self.judul


class KaryaMahasiswa(models.Model):
    KATEGORI_CHOICES = [
        ('web', 'Web App'),
        ('mobile', 'Mobile App'),
        ('ai', 'AI / Data Science'),
        ('media', 'Media Pembelajaran'),
    ]
    judul = models.CharField(max_length=200)
    nama_mahasiswa = models.CharField(max_length=150)
    angkatan = models.CharField(max_length=10)
    kategori = models.CharField(max_length=20, choices=KATEGORI_CHOICES)
    deskripsi = models.TextField()
    gambar = models.ImageField(upload_to='karya/', blank=True, null=True)
    link_demo = models.URLField(blank=True, null=True)

    class Meta:
        verbose_name_plural = "Karya Mahasiswa"

    def __str__(self):
        return f"{self.judul} - {self.nama_mahasiswa}"


class MataKuliah(models.Model):
    SEMESTER_CHOICES = [(i, f'Semester {i}') for i in range(1, 9)]
    kode = models.CharField(max_length=20, unique=True)
    nama = models.CharField(max_length=150)
    sks = models.PositiveIntegerField(default=3)
    semester = models.IntegerField(choices=SEMESTER_CHOICES)
    rumpun = models.CharField(max_length=100, help_text="Contoh: RPL, Jaringan, Kependidikan")

    class Meta:
        ordering = ['semester', 'kode']
        verbose_name_plural = "Mata Kuliah"

    def __str__(self):
        return f"{self.kode} - {self.nama}"
