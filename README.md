# Content-Planner-Tracker
# 📱 Content Planner

A Python application for content creators to plan, track, and analyze content across multiple social media platforms.

## ✨ Features

- 📊 **Comprehensive Dashboard**: Overview of all content with key metrics
- 💡 **Idea Bank**: Never lose a content idea again
- 📅 **Content Calendar**: Plan and schedule posts across platforms
- 🎬 **Status Tracking**: Track content from idea to publication
- 📈 **Analytics Tracking**: Monitor views, likes, comments, and shares
- 📱 **Multi-Platform Support**: YouTube, Instagram, TikTok, Twitter, Facebook
- 🏷️ **Tag Management**: Organize content with tags and keywords
- 📝 **Script Storage**: Write and store content scripts
- 💾 **Data Persistence**: All data automatically saved

## 🎯 Content Workflow

💡 Idea → 📝 Planned → 🎬 In Production → ✂️ Editing → 📅 Scheduled → ✅ Published → 📦 Archived

## 🛠️ Technologies Used

- Python 3.x
- JSON (data storage)
- datetime (date/time handling)

## 📦 Installation

1. Clone this repository:
```bash
git clone https://github.com/YOUR_USERNAME/content-planner.git
cd content-planner
```

2. No additional dependencies required! (Pure Python)

3. Run the application:
```bash
python content_planner.py
```

## 💡 Usage

The application provides an interactive menu with 11 options:

1. **Dashboard** - View comprehensive overview and metrics
2. **Add Content** - Create new content ideas
3. **View All Content** - Display complete content list
4. **View by Status** - Group content by current status
5. **View by Platform** - Group content by platform
6. **Content Calendar** - See this week's scheduled content
7. **Update Status** - Change content status
8. **Edit Content** - Modify titles, scripts, notes, tags
9. **Update Analytics** - Track performance metrics
10. **Delete Content** - Remove content items
11. **Exit** - Save and exit

## 📊 Supported Platforms

- 🎥 **YouTube**: Videos, Shorts, Livestreams
- 📸 **Instagram**: Posts, Reels, Stories, Carousels
- 🎵 **TikTok**: Videos
- 🐦 **Twitter**: Tweets, Threads
- 👥 **Facebook**: Posts, Videos, Stories

## 📈 Analytics Tracked

- 👁️ Views
- 👍 Likes
- 💬 Comments
- 🔄 Shares
- 📊 Engagement Rate (auto-calculated)

  
## 🔮 Future Enhancements

- Export to Excel with analytics charts
- Best posting times recommendations
- Content performance comparisons
- Automated posting integration
- Collaboration features for teams
- Mobile app version

## 📝 License

This project is open source and available under the MIT License.

## 👤 Author

**Abhivarshitha Chowdary**
- GitHub: [@abhivarshithachowdary3-sys](https://github.com/abhivarshithachowdary3-sys)

## 🙏 Acknowledgments

Built to help content creators stay organized and track their content journey. Keep creating! 🚀
```

---

### **Create .gitignore:**
```
# Data files - don't upload personal content!
content_items.json

# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python

# Virtual Environment
venv/
env/
ENV/

# IDE
.vscode/
.idea/
*.swp
*.swo

# OS
.DS_Store
Thumbs.db
```

---

### **Create requirements.txt:**
```
# No external dependencies required
# Pure Python implementation
