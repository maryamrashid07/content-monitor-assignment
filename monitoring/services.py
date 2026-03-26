from .models import Keyword, ContentItem, Flag
from datetime import datetime
from django.utils.dateparse import parse_datetime

# Mock dataset provided in the assignment [cite: 34]
MOCK_DATA = [
    {"title": "Learn Django Fast", "body": "Django is a powerful Python framework", "source": "Blog A", "last_updated": "2026-03-20T10:00:00Z"},
    {"title": "Cooking Tips", "body": "Best recipes for beginners", "source": "Blog B", "last_updated": "2026-03-20T10:00:00Z"}
]

def calculate_score(keyword_name, title, body):
    """Deterministic scoring mechanism [cite: 40]"""
    kw = keyword_name.lower()
    t = title.lower()
    b = body.lower()

    if kw == t:
        return 100 # Exact keyword match in title [cite: 41]
    elif kw in t:
        return 70  # Partial keyword match in title [cite: 42]
    elif kw in b:
        return 40  # Keyword appears only in body [cite: 43]
    return 0

def run_content_scan():
    """Ingests content, scores matches, and applies suppression logic."""
    keywords = Keyword.objects.all()
    if not keywords.exists():
        return {"message": "No keywords to monitor."}

    flags_created_or_updated = 0

    for data in MOCK_DATA:
        # 1. Ingest/Update Content
        new_last_updated = parse_datetime(data['last_updated'])
        
        # Check if we already have this content based on title and source
        item = ContentItem.objects.filter(title=data['title'], source=data['source']).first()
        content_changed = False

        if item:
            # Check if the content is newer than what we have in the DB
            if new_last_updated > item.last_updated:
                item.body = data['body']
                item.last_updated = new_last_updated
                item.save()
                content_changed = True # This is the signal for our suppression logic [cite: 53]
        else:
            item = ContentItem.objects.create(
                title=data['title'],
                source=data['source'],
                body=data['body'],
                last_updated=new_last_updated
            )
            content_changed = True

        # 2. Match and Flag
        for keyword in keywords:
            score = calculate_score(keyword.name, item.title, item.body)
            
            if score > 0:
                flag, created = Flag.objects.get_or_create(
                    keyword=keyword, 
                    content_item=item, 
                    defaults={'score': score, 'status': 'pending'}
                )

                # 3. Suppression Logic [cite: 50, 51]
                if not created:
                    # If it was previously marked irrelevant, only resurface if content changed [cite: 52, 54]
                    if flag.status == 'irrelevant' and content_changed:
                        flag.status = 'pending'
                        flag.score = score
                        flag.save()
                        flags_created_or_updated += 1
                else:
                    flags_created_or_updated += 1

    return {"message": f"Scan complete. {flags_created_or_updated} flags triggered or updated."}