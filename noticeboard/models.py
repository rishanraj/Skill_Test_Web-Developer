from django.db import models

class Department(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)
    is_active = models.BooleanField(default=True)

    class Meta:  # Fixed: capital M
        ordering = ['name']

    def __str__(self):
        return self.name


class Notice(models.Model):
    CATEGORY_CHOICES = [
        ('General', 'General'),
        ('Academic', 'Academic'),
        ('Examination', 'Examination'),
    ]

    title = models.CharField(max_length=200)
    body = models.TextField()
    contact_email = models.EmailField()
    created_at = models.DateTimeField(auto_now_add=True)

    department = models.ForeignKey(
        Department,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='notices',
    )

    # Added Q5(a) fields
    category = models.CharField(
        max_length=20,
        choices=CATEGORY_CHOICES,
        default='General',
    )
    publish_date = models.DateField()
    attachment = models.FileField(
        upload_to='notices/',
        blank=True,
        null=True,
    )

    def __str__(self):
        return self.title