# 🚨 LarkSentinel: Smart CI/CD Alerts

**LarkSentinel** is a lightweight, resilient webhook server built for the **DevNetwork [AI + ML] Hackathon 2026**. It acts as a smart bridge between your CI/CD pipeline (like Netlify or GitHub Actions) and your Lark workspace, turning chaotic and silent deployment failures into actionable, rich chat notifications.

By leveraging **Lark's Custom Bot API and Message Cards**, developers receive instant context about what broke and where, without ever leaving their communication hub.

---

## ✨ Features
* **Real-Time Alerts:** Catches outgoing webhooks from failing deployments instantly.
* **Rich UI Integration:** Uses Lark's Interactive Message Cards to display the exact branch, error summary, and project name.
* **Actionable Workflows:** Includes direct action buttons to jump straight to the broken commit on GitHub.
* **Lightweight:** Built with Python and Flask, making it incredibly easy to deploy and scale.

---

## 🛠️ Prerequisites
Before running this project, ensure you have the following installed:
* Python 3.8+
* `pip` (Python package installer)
* A [Lark Workspace](https://www.larksuite.com/) account
* `ngrok` or `localtunnel` (for local testing and exposing the webhook to the internet)

---

## 🚀 Installation & Setup

### 1. Clone the repository

git clone [https://github.com/reuliz/larksentinel.git]
cd larksentinel

### 3. Create your Channel & Activate the Lark Bot
For the alerts to reach your team, you must set up a dedicated group chat and activate a Custom Webhook Bot inside it:

1. Open your [Lark Workspace](https://www.larksuite.com/) and create a **New Group Chat** (name it something like "CI/CD Alerts").
2. Inside the new group, click on the **Settings** icon (the `...` in the top right corner).
3. Scroll down the right sidebar to the **Bots** section and click **Add Bot**.
4. Search for **Custom Bot** (Webhook Bot) and select it.
5. Name your bot `LarkSentinel`, give it a short description, and click **Add**.
6. **Crucial Step:** The platform will generate a unique **Webhook URL**. Copy it!
7. Open the `app.py` file in your repository and paste this URL inside the quotes of the `LARK_WEBHOOK_URL`
