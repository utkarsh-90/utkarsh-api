from django.db import models
from django.utils.text import slugify


class SiteConfig(models.Model):
    location = models.CharField(max_length=200, blank=True)
    reading_now = models.CharField(max_length=200, blank=True)
    building_now = models.CharField(max_length=200, blank=True)
    writing_now = models.CharField(max_length=200, blank=True)

    class Meta:
        verbose_name = "Site configuration"
        verbose_name_plural = "Site configuration"

    def __str__(self):
        return "Site configuration"

    def save(self, *args, **kwargs):
        self.pk = 1
        super().save(*args, **kwargs)

    @classmethod
    def get_solo(cls):
        obj, _ = cls.objects.get_or_create(
            pk=1,
            defaults={
                "location": "",
                "reading_now": "",
                "building_now": "",
                "writing_now": "",
            },
        )
        return obj


class Post(models.Model):
    CATEGORY_CHOICES = [
        ("ai", "AI"),
        ("geopolitics", "Geopolitics"),
        ("finance", "Finance"),
        ("tech", "Tech"),
        ("philosophy", "Philosophy"),
    ]
    STATUS_CHOICES = [
        ("draft", "Draft"),
        ("published", "Published"),
    ]

    title = models.CharField(max_length=300)
    slug = models.SlugField(max_length=300, unique=True, blank=True)
    date = models.DateField()
    read_time = models.CharField(max_length=20)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    excerpt = models.TextField()
    body = models.TextField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="draft")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-date", "-created_at"]

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.title)
            slug = base_slug
            counter = 1
            while Post.objects.filter(slug=slug).exclude(pk=self.pk).exists():
                slug = f"{base_slug}-{counter}"
                counter += 1
            self.slug = slug
        super().save(*args, **kwargs)


class Project(models.Model):
    STATUS_CHOICES = [
        ("shipped", "Shipped"),
        ("wip", "Work in progress"),
        ("archived", "Archived"),
    ]

    name = models.CharField(max_length=200)
    slug = models.SlugField(max_length=200, unique=True, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES)
    description = models.TextField()
    stack = models.JSONField(default=list)
    problem = models.TextField(blank=True)
    approach = models.TextField(blank=True)
    learned = models.TextField(blank=True)
    github_url = models.URLField(blank=True)
    live_url = models.URLField(blank=True)
    sort_order = models.IntegerField(default=0)

    class Meta:
        ordering = ["sort_order", "name"]

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.name)
            slug = base_slug
            counter = 1
            while Project.objects.filter(slug=slug).exclude(pk=self.pk).exists():
                slug = f"{base_slug}-{counter}"
                counter += 1
            self.slug = slug
        super().save(*args, **kwargs)


class ReadingItem(models.Model):
    FORMAT_CHOICES = [
        ("book", "Book"),
        ("paper", "Paper"),
        ("essay", "Essay"),
    ]
    SECTION_CHOICES = [
        ("currently_reading", "Currently reading"),
        ("recent", "Recent"),
        ("papers", "Papers"),
        ("bounced", "Bounced"),
    ]

    title = models.CharField(max_length=300)
    author = models.CharField(max_length=200)
    year = models.IntegerField(null=True, blank=True)
    format = models.CharField(max_length=20, choices=FORMAT_CHOICES)
    note = models.TextField(blank=True)
    reason = models.TextField(blank=True)
    section = models.CharField(max_length=20, choices=SECTION_CHOICES)
    sort_order = models.IntegerField(default=0)

    class Meta:
        ordering = ["section", "sort_order", "title"]

    def __str__(self):
        return f"{self.title} — {self.author}"


class AboutSection(models.Model):
    SECTION_KEY_CHOICES = [
        ("who", "Who"),
        ("what", "What"),
        ("why", "Why"),
    ]

    section_key = models.CharField(max_length=10, choices=SECTION_KEY_CHOICES, unique=True)
    body = models.TextField()

    class Meta:
        ordering = ["section_key"]

    def __str__(self):
        return self.get_section_key_display()


class ContactLink(models.Model):
    label = models.CharField(max_length=100)
    url = models.URLField()
    sort_order = models.IntegerField(default=0)

    class Meta:
        ordering = ["sort_order", "label"]

    def __str__(self):
        return self.label
