# blog_app/models.py

from django.db import models
from django.utils import timezone
from django.urls import reverse
from django.utils.text import slugify

class Category(models.Model):
    title = models.CharField(max_length=100, unique=True, verbose_name="Назва категорії")
    description = models.TextField(blank=True, verbose_name="Опис")
    icon = models.CharField(max_length=50, blank=True, verbose_name="Код Font Awesome іконки")
    
    class Meta:
        verbose_name_plural = "Категорії"
        ordering = ['title']

    def __str__(self):
        return self.title

class Tag(models.Model):
    title = models.CharField(max_length=50, unique=True, verbose_name="Тег")

    class Meta:
        verbose_name_plural = "Теги"
        ordering = ['title']

    def __str__(self):
        return self.title

class Article(models.Model):
    title = models.CharField(max_length=200, verbose_name="Заголовок")
    author = models.CharField(max_length=100, verbose_name="Автор")
    text = models.TextField(verbose_name="Текст статті")
    # ImageField вимагає Pillow (є в requirements.txt)
    image = models.ImageField(upload_to='article_images/', blank=True, null=True, verbose_name="Зображення")
    publication_date = models.DateTimeField(default=timezone.now, verbose_name="Дата публікації")
    is_published = models.BooleanField(default=False, verbose_name="Опубліковано")
    
    # Зв'язок 1:N (ForeignKey)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='articles', verbose_name="Категорія")
    # Зв'язок N:M (ManyToManyField)
    tag = models.ManyToManyField(Tag, blank=True, related_name='articles', verbose_name="Теги")

    slug = models.SlugField(max_length=250, unique=True, editable=False)

    class Meta:
        verbose_name_plural = "Статті"
        ordering = ['-publication_date']

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title

class Comment(models.Model):
    text = models.TextField(verbose_name="Текст коментаря")
    author = models.CharField(max_length=100, verbose_name="Автор коментаря")
    publication_date = models.DateTimeField(default=timezone.now, verbose_name="Дата публікації")
    
    # Зв'язок 1:N (ForeignKey)
    article = models.ForeignKey(Article, on_delete=models.CASCADE, related_name='comments', verbose_name="Стаття")

    class Meta:
        verbose_name_plural = "Коментарі"
        ordering = ['publication_date']

    def __str__(self):
        return f"Коментар від {self.author} до {self.article.title[:20]}..."