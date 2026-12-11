from django.utils.text import slugify


def slug_unique(instance, source):
    """Génère un slug unique pour l'instance à partir d'un texte source."""
    base = slugify(source) or "element"
    slug, n = base, 2
    modele = instance.__class__
    while modele.objects.filter(slug=slug).exclude(pk=instance.pk).exists():
        slug = f"{base}-{n}"
        n += 1
    return slug
