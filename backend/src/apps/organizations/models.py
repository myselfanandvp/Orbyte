from django.db import models
from django.utils.text import slugify

class Organization(models.Model):
    name = models.CharField(max_length=160)
    slug = models.SlugField(max_length=180, unique=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    class Meta:
        ordering = ["name"]
        indexes = [models.Index(fields=["is_active", "name"])]
    def save(self, *args, **kwargs):
        if not self.slug:
            base = slugify(self.name)[:160] or "organization"
            candidate, suffix = base, 2
            while Organization.objects.filter(slug=candidate).exclude(pk=self.pk).exists():
                candidate, suffix = f"{base}-{suffix}", suffix + 1
            self.slug = candidate
        super().save(*args, **kwargs)
    def __str__(self):
        return self.name

class Department(models.Model):
    organization = models.ForeignKey(Organization, on_delete=models.CASCADE, related_name="departments")
    name = models.CharField(max_length=120)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    class Meta:
        ordering = ["name"]
        constraints = [models.UniqueConstraint(fields=["organization", "name"], name="uniq_department_per_org")]
        indexes = [models.Index(fields=["organization", "name"])]
    def __str__(self):
        return f"{self.name} ({self.organization.slug})"
