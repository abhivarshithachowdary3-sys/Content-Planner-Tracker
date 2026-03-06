import json
import os
from datetime import datetime, timedelta

CONTENT_FILE = 'content_planner.json'
PLATFORMS = [
    "youtube",
    "instagram", 
    "tiktok",
    "twitter",
    "facebook"
]

CONTENT_TYPES = {
    "youtube": ["video", "short", "livestream"],
    "instagram": ["post", "reel", "story", "carousel"],
    "tiktok": ["video"],
    "twitter": ["tweet", "thread"],
    "facebook": ["post", "video", "story"]
}

STATUSES = [ 'idea',
            'Planned',
            'In Production',
            'Editing',
            'Scheduled',
            'Published',
            'Archived'
]

STATUS_DISPLAY = {
    "idea": "💡 Idea",
    "planned": "📝 Planned",
    "in_production": "🎬 In Production",
    "editing": "✂️ Editing",
    "scheduled": "📅 Scheduled",
    "published": "✅ Published",
    "archived": "📦 Archived"
}

PLATFORM_DISPLAY = {
    "youtube": "🎥 YouTube",
    "instagram": "📸 Instagram",
    "tiktok": "🎵 TikTok",
    "twitter": "🐦 Twitter",
    "facebook": "👥 Facebook"
}

def loadcontent():
    if os.path.exists(CONTENT_FILE):
        with open(CONTENT_FILE, "r") as file:
            return json.load(file)
    return []

def savecontent(content_items):
    with open(CONTENT_FILE, "w") as file:
        json.dump(content_items, file, indent = 4)

def generate_id(content_items):
    if len(content_items) == 0:
        return 1
    return max(item["id"] for item in content_items) + 1

content_items = loadcontent()

print("="*40)
print("Welcome to the Content Planner!")
print("="*40)

def add_content():
    print("\n--- Add New Content ---")

    title = input("Content Title/Topic:").strip()
    if title == "":
        print("Title cannot be empty.")
        return 
    
    print("\nPlatform:")
    for i, platform in enumerate(PLATFORMS, 1):
        print(f"{i}. {PLATFORM_DISPLAY[platform]}")

    try:
        platform_choice = int(input("Choose a platform (1-5): "))
        if 1 <= platform_choice <= len(PLATFORMS):
            platform = PLATFORMS[platform_choice - 1]
        else:
            print("Invalid platform choice.")
            return
    except ValueError:
        print("Invalid input. Please enter a valid number.")
        return
    
    types = CONTENT_TYPES[platform]
    print(f"\nContent type for {PLATFORM_DISPLAY[platform]}:")
    for i, ctype in enumerate(types, 1):
        print(f"{i}. {ctype.capitalize()}")

    try:
        type_choice = int(input(f"Choose a content type (1-{len(types)}): "))
        if 1 <= type_choice <= len(types):
            content_type = types[type_choice - 1]
        else:
            print("Invalid content type choice.")
            return
    except ValueError: 
        print("Invalid input. Please enter a valid number.")
        return
    scheduled_input = input("Scheduled date (optional, YYYY-MM-DD): ").strip()
    scheduled_date = scheduled_input if scheduled_input else None
    
    # Tags/keywords
    tags_input = input("Tags/keywords (comma-separated, optional): ").strip()
    tags = [tag.strip() for tag in tags_input.split(",")] if tags_input else []
    
    # Notes
    notes = input("Notes (optional): ").strip()
    
    # Script/Description (NEW - add this!)
    print("\nScript/Description (optional, press Enter to skip):")
    print("(You can add/edit this later)")
    script = input("> ").strip()
    
    # Create content item
    content = {
        "id": generate_id(content_items),
        "title": title,
        "platform": platform,
        "content_type": content_type,
        "status": "idea",
        "scheduled_date": scheduled_date,
        "published_date": None,
        "tags": tags,
        "notes": notes,
        "script": script,  # ← Now uses user input instead of ""
        "analytics": {
            "views": 0,
            "likes": 0,
            "comments": 0,
            "shares": 0
        },
        "created_date": datetime.now().strftime("%Y-%m-%d"),
        "last_updated": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

def view_all_content():
    """Display all content items"""
    if len(content_items) == 0:
        print("\nNo content yet! Add your first content idea.")
        return
    
    print("\n" + "="*90)
    print("                           ALL CONTENT")
    print("="*90)
    
    # Sort by created date (newest first)
    sorted_content = sorted(content_items, key=lambda x: x["created_date"], reverse=True)
    
    for item in sorted_content:
        status_icon = STATUS_DISPLAY[item["status"]]
        platform_icon = PLATFORM_DISPLAY[item["platform"]]
        
        print(f"\n{status_icon} | ID: {item['id']} | {platform_icon}")
        print(f"   📌 {item['title']}")
        print(f"   📁 Type: {item['content_type'].capitalize()}")
        
        if item['scheduled_date']:
            print(f"   📅 Scheduled: {item['scheduled_date']}")
        
        if item['published_date']:
            print(f"   ✅ Published: {item['published_date']}")
            print(f"   📊 Views: {item['analytics']['views']} | Likes: {item['analytics']['likes']}")
        
        if item['tags']:
            print(f"   🏷️  Tags: {', '.join(item['tags'])}")
        
        if item['notes']:
            print(f"   📝 Notes: {item['notes'][:50]}...")
    
    print("\n" + "="*90)

def view_by_status():
    """Display content grouped by status"""
    if len(content_items) == 0:
        print("\nNo content yet!")
        return
    
    print("\n" + "="*90)
    print("                        CONTENT BY STATUS")
    print("="*90)
    
    # Group by status
    by_status = {}
    for status in STATUSES:
        by_status[status] = []
    
    for item in content_items:
        by_status[item["status"]].append(item)
    
    # Display each status group
    for status in STATUSES:
        items = by_status[status]
        if len(items) > 0:
            print(f"\n{STATUS_DISPLAY[status]} ({len(items)})")
            print("-" * 90)
            
            for item in sorted(items, key=lambda x: x["created_date"], reverse=True):
                platform_icon = PLATFORM_DISPLAY[item["platform"]]
                print(f"  • {item['title']} - {platform_icon}")
                if item['scheduled_date']:
                    print(f"    📅 {item['scheduled_date']}")
    
    print("\n" + "="*90)

def view_by_platform():
    """Display content grouped by platform"""
    if len(content_items) == 0:
        print("\nNo content yet!")
        return
    
    print("\n" + "="*90)
    print("                       CONTENT BY PLATFORM")
    print("="*90)
    
    # Group by platform
    by_platform = {}
    for platform in PLATFORMS:
        by_platform[platform] = []
    
    for item in content_items:
        by_platform[item["platform"]].append(item)
    
    # Display each platform group
    for platform in PLATFORMS:
        items = by_platform[platform]
        if len(items) > 0:
            print(f"\n{PLATFORM_DISPLAY[platform]} ({len(items)})")
            print("-" * 90)
            
            for item in sorted(items, key=lambda x: x["created_date"], reverse=True):
                status_icon = STATUS_DISPLAY[item["status"]]
                print(f"  • {status_icon} {item['title']}")
    
    print("\n" + "="*90)

def content_calendar():
    """Show content scheduled for this week"""
    print("\n" + "="*90)
    print("                       CONTENT CALENDAR - THIS WEEK")
    print("="*90)
    
    # Get this week's date range
    today = datetime.now()
    week_start = today - timedelta(days=today.weekday())
    week_end = week_start + timedelta(days=6)
    
    print(f"\n📅 Week of {week_start.strftime('%Y-%m-%d')} to {week_end.strftime('%Y-%m-%d')}")
    print("-" * 90)
    
    # Find scheduled content for this week
    scheduled_this_week = []
    for item in content_items:
        if item.get('scheduled_date'):
            try:
                sched_date = datetime.strptime(item['scheduled_date'], '%Y-%m-%d')
                if week_start <= sched_date <= week_end:
                    scheduled_this_week.append((sched_date, item))
            except:
                pass
    
    if len(scheduled_this_week) == 0:
        print("\nNo content scheduled for this week.")
    else:
        # Sort by date
        scheduled_this_week.sort(key=lambda x: x[0])
        
        for sched_date, item in scheduled_this_week:
            day_name = sched_date.strftime('%A')
            platform_icon = PLATFORM_DISPLAY[item["platform"]]
            status_icon = STATUS_DISPLAY[item["status"]]
            
            print(f"\n{day_name}, {item['scheduled_date']}")
            print(f"  {platform_icon} {status_icon}")
            print(f"  📌 {item['title']}")
    
    print("\n" + "="*90)

def update_status():
    """Update the status of a content item"""
    if len(content_items) == 0:
        print("\nNo content to update!")
        return
    
    # Show all content
    print("\n--- YOUR CONTENT ---")
    for item in content_items:
        print(f"ID {item['id']}: {item['title']} [{STATUS_DISPLAY[item['status']]}] - {PLATFORM_DISPLAY[item['platform']]}")
    
    # Get content ID
    try:
        content_id = int(input("\nEnter content ID to update: "))
        
        # Find content
        content = None
        for c in content_items:
            if c["id"] == content_id:
                content = c
                break
        
        if not content:
            print("Content not found!")
            return
        
        # Show current status
        print(f"\nCurrent status: {STATUS_DISPLAY[content['status']]}")
        
        # Show status options
        print("\nNew status:")
        for i, status in enumerate(STATUSES, 1):
            print(f"{i}. {STATUS_DISPLAY[status]}")
        
        # Get new status
        choice = int(input(f"\nChoose new status (1-{len(STATUSES)}): "))
        
        if 1 <= choice <= len(STATUSES):
            new_status = STATUSES[choice - 1]
            content["status"] = new_status
            content["last_updated"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            
            # If published, ask for publish date
            if new_status == "published":
                pub_date = input("Publish date (press Enter for today, or YYYY-MM-DD): ").strip()
                if pub_date == "":
                    content["published_date"] = datetime.now().strftime("%Y-%m-%d")
                else:
                    content["published_date"] = pub_date
            
            savecontent(content_items)
            print(f"\n✓ Status updated to: {STATUS_DISPLAY[new_status]}")
        else:
            print("Invalid choice!")
    
    except ValueError:
        print("Please enter a valid number!")

def update_analytics():
    """Update analytics for published content"""
    # Filter published content
    published = [item for item in content_items if item["status"] == "published"]
    
    if len(published) == 0:
        print("\nNo published content yet!")
        return
    
    print("\n--- PUBLISHED CONTENT ---")
    for item in published:
        print(f"ID {item['id']}: {item['title']} - {PLATFORM_DISPLAY[item['platform']]}")
        print(f"  Current: {item['analytics']['views']} views, {item['analytics']['likes']} likes")
    
    # Get content ID
    try:
        content_id = int(input("\nEnter content ID to update analytics: "))
        
        # Find content
        content = None
        for c in published:
            if c["id"] == content_id:
                content = c
                break
        
        if not content:
            print("Content not found!")
            return
        
        print(f"\n--- UPDATE ANALYTICS FOR: {content['title']} ---")
        
        # Get analytics
        try:
            views = int(input(f"Views (current: {content['analytics']['views']}): "))
            likes = int(input(f"Likes (current: {content['analytics']['likes']}): "))
            comments = int(input(f"Comments (current: {content['analytics']['comments']}): "))
            shares = int(input(f"Shares (current: {content['analytics']['shares']}): "))
            
            content['analytics'] = {
                "views": views,
                "likes": likes,
                "comments": comments,
                "shares": shares
            }
            
            content["last_updated"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            savecontent(content_items)
            
            print("\n✓ Analytics updated successfully!")
            
            # Calculate engagement rate
            if views > 0:
                engagement = ((likes + comments + shares) / views) * 100
                print(f"  Engagement Rate: {engagement:.2f}%")
        
        except ValueError:
            print("Please enter valid numbers!")
    
    except ValueError:
        print("Please enter a valid number!")

def edit_content():
    """Edit content details (title, script, notes, tags)"""
    if len(content_items) == 0:
        print("\nNo content to edit!")
        return
    
    # Show all content
    print("\n--- YOUR CONTENT ---")
    for item in content_items:
        print(f"ID {item['id']}: {item['title']} - {PLATFORM_DISPLAY[item['platform']]}")
    
    try:
        content_id = int(input("\nEnter content ID to edit: "))
        
        # Find content
        content = None
        for c in content_items:
            if c["id"] == content_id:
                content = c
                break
        
        if not content:
            print("Content not found!")
            return
        
        print(f"\n--- EDITING: {content['title']} ---")
        print("(Press Enter to keep current value)")
        
        # Title
        new_title = input(f"Title [{content['title']}]: ").strip()
        if new_title:
            content['title'] = new_title
        
        # Script
        print(f"\nCurrent script: {content['script'][:100]}..." if content['script'] else "\nNo script yet")
        update_script = input("Update script? (y/n): ").lower()
        if update_script == 'y':
            new_script = input("New script: ").strip()
            if new_script:
                content['script'] = new_script
        
        # Notes
        new_notes = input(f"Notes [{content['notes']}]: ").strip()
        if new_notes:
            content['notes'] = new_notes
        
        # Tags
        current_tags = ', '.join(content['tags']) if content['tags'] else "None"
        new_tags = input(f"Tags [{current_tags}]: ").strip()
        if new_tags:
            content['tags'] = [tag.strip() for tag in new_tags.split(",")]
        
        # Scheduled date
        new_date = input(f"Scheduled date [{content['scheduled_date']}]: ").strip()
        if new_date:
            content['scheduled_date'] = new_date
        
        content["last_updated"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        savecontent(content_items)
        
        print("\n✓ Content updated successfully!")
    
    except ValueError:
        print("Please enter a valid number!")

def dashboard():
    """Show comprehensive dashboard with all key metrics"""
    if len(content_items) == 0:
        print("\nNo content yet! Start planning your content.")
        return
    
    print("\n" + "="*90)
    print("                            DASHBOARD")
    print("="*90)
    
    # Calculate metrics
    total = len(content_items)
    by_status = {}
    by_platform = {}
    
    for status in STATUSES:
        by_status[status] = 0
    for platform in PLATFORMS:
        by_platform[platform] = 0
    
    for item in content_items:
        by_status[item["status"]] += 1
        by_platform[item["platform"]] += 1
    
    # Overview
    print(f"\n📊 OVERVIEW")
    print(f"   Total Content: {total}")
    print(f"   Ideas: {by_status['idea']}")
    print(f"   In Progress: {by_status['planned'] + by_status['in_production'] + by_status['editing']}")
    print(f"   Published: {by_status['published']}")
    
    # Platform breakdown
    print(f"\n📱 PLATFORM BREAKDOWN")
    for platform in PLATFORMS:
        count = by_platform[platform]
        if count > 0:
            print(f"   {PLATFORM_DISPLAY[platform]}: {count}")
    
    # This week's schedule
    today = datetime.now()
    week_start = today - timedelta(days=today.weekday())
    week_end = week_start + timedelta(days=6)
    
    scheduled_this_week = []
    for item in content_items:
        if item.get('scheduled_date'):
            try:
                sched_date = datetime.strptime(item['scheduled_date'], '%Y-%m-%d')
                if week_start <= sched_date <= week_end:
                    scheduled_this_week.append((sched_date, item))
            except:
                pass
    
    if scheduled_this_week:
        print(f"\n📅 THIS WEEK'S SCHEDULE ({len(scheduled_this_week)})")
        for sched_date, item in sorted(scheduled_this_week, key=lambda x: x[0]):
            day_name = sched_date.strftime('%A')
            print(f"   {day_name}: {item['title']} - {PLATFORM_DISPLAY[item['platform']]}")
    
    # Ideas waiting
    ideas = [item for item in content_items if item['status'] == 'idea']
    if ideas:
        print(f"\n💡 IDEAS WAITING ({len(ideas)})")
        for item in ideas[:5]:  # Show first 5
            print(f"   • {item['title']} - {PLATFORM_DISPLAY[item['platform']]}")
        if len(ideas) > 5:
            print(f"   ... and {len(ideas) - 5} more")
    
    # Recent performance
    published = [item for item in content_items if item['status'] == 'published' and item['analytics']['views'] > 0]
    if published:
        print(f"\n📊 RECENT PERFORMANCE")
        # Sort by views
        top_performing = sorted(published, key=lambda x: x['analytics']['views'], reverse=True)[:3]
        for item in top_performing:
            print(f"   {PLATFORM_DISPLAY[item['platform']]} {item['title']}")
            print(f"      👁️ {item['analytics']['views']} views | 👍 {item['analytics']['likes']} likes")
    
    print("\n" + "="*90)


def delete_content():
    """Delete a content item"""
    if len(content_items) == 0:
        print("\nNo content to delete!")
        return
    
    # Show all content
    print("\n--- YOUR CONTENT ---")
    for item in content_items:
        print(f"ID {item['id']}: {item['title']} [{STATUS_DISPLAY[item['status']]}] - {PLATFORM_DISPLAY[item['platform']]}")
    
    try:
        content_id = int(input("\nEnter content ID to delete: "))
        
        # Find and remove content
        for i, item in enumerate(content_items):
            if item["id"] == content_id:
                confirm = input(f"Delete '{item['title']}'? (y/n): ").lower()
                
                if confirm == "y":
                    deleted = content_items.pop(i)
                    savecontent(content_items)
                    print(f"\n✓ Content '{deleted['title']}' deleted!")
                else:
                    print("Deletion cancelled.")
                return
        
        print("Content not found!")
    
    except ValueError:
        print("Please enter a valid number!")

# Load existing content
content_items = loadcontent()

print("="*60)
print("          CONTENT PLANNER")
print("="*60)

# Main menu loop
while True:
    print("\n--- MAIN MENU ---")
    print("1. 📊 Dashboard")
    print("2. ➕ Add Content")
    print("3. 📋 View All Content")
    print("4. 🗂️  View by Status")
    print("5. 📱 View by Platform")
    print("6. 📅 Content Calendar (This Week)")
    print("7. ✏️  Update Status")
    print("8. 📝 Edit Content")
    print("9. 📈 Update Analytics")
    print("10. 🗑️  Delete Content")
    print("11. 💾 Exit")
    
    choice = input("\nChoose option (1-11): ")
    
    if choice == "1":
        dashboard()
    
    elif choice == "2":
        add_content()
    
    elif choice == "3":
        view_all_content()
    
    elif choice == "4":
        view_by_status()
    
    elif choice == "5":
        view_by_platform()
    
    elif choice == "6":
        content_calendar()
    
    elif choice == "7":
        update_status()
    
    elif choice == "8":
        edit_content()
    
    elif choice == "9":
        update_analytics()
    
    elif choice == "10":
        delete_content()
    
    elif choice == "11":
        print("\n💾 All content saved!")
        print("Keep creating amazing content! 🚀")
        break
    
    else:
        print("Invalid choice! Please enter 1-11.")