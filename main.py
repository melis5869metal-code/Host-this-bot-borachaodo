import random
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ConversationHandler,
    ContextTypes,
    filters,
)

TOKEN = "8648372104:AAF83oNi-UmIoCshytqgwyFuuxVNurOOg20"

ASK_USER = 1

starts = [
    "Vouch",
    "Huge vouch for",
    "+Rep",
    "Can vouch for",
    "Another vouch for",
    "Massive shoutout to",
    "Big vouch for",
    "Easy vouch for",
    "Strong vouch for",
    "Major +rep for",
    "Nothing but good things to say about",
    "Highly recommend",
    "100% vouch for",
    "Full vouch for",
    "Verified vouch for",
    "Trusted seller",
    "Great experience with",
    "Excellent service from",
    "Smooth deal with",
    "Quick and easy transaction with",
    "Professional service by",
    "Legit and trusted",
    "Top-tier service from",
    "Shoutout to",
    "Big thanks to",
    "A+ experience with",
    "Reliable and trusted",
    "Another successful deal with",
    "Would recommend",
    "One more vouch for"
]

services = [
    "Instagram unban",
    "Instagram account recovery",
    "Instagram disabled account appeal",
    "Instagram suspension removal",
    "Instagram verification assistance",
    "Instagram hacked account recovery",
    "Instagram business account recovery",
    "Instagram login issue resolution",
    "Instagram support guidance",
    "Instagram appeal submission help",
    "Facebook account recovery",
    "Facebook disabled account appeal",
    "Facebook suspension assistance",
    "Facebook hacked account recovery",
    "Facebook page recovery",
    "Facebook business manager support",
    "Facebook ad account recovery",
    "Facebook restriction removal",
    "Facebook account support",
    "Facebook appeal assistance",
    "Meta account recovery",
    "Meta support guidance",
    "Meta verification assistance",
    "Meta account issue resolution",
    "Meta appeal support",
    "TikTok account recovery",
    "TikTok unban assistance",
    "TikTok appeal guidance",
    "TikTok suspended account recovery",
    "TikTok support assistance"
]

reviews = [
    "smooth and fast",
    "very patient with me",
    "great communication",
    "professional throughout",
    "kept me updated",
    "helped me step by step",
    "super easy process",
    "answered all my questions",
    "quick response time",
    "easy to work with",
    "friendly and respectful",
    "made everything simple",
    "explained everything clearly",
    "delivered exactly as discussed",
    "always available when needed",
    "very knowledgeable",
    "fast and reliable",
    "handled everything professionally",
    "excellent customer service",
    "transparent from start to finish",
    "made the process stress-free",
    "went above and beyond",
    "responsive and helpful",
    "answered every concern I had",
    "provided regular updates",
    "extremely efficient",
    "honest and trustworthy",
    "made me feel comfortable",
    "helped me the entire way",
    "one of the best experiences I've had"
]

endings = [
    "highly recommended",
    "10/10",
    "trusted seller",
    "would use again",
    "definitely back",
    "legit service",
    "great experience",
    "very satisfied",
    "worth it",
    "vouch",
    "easy deal",
    "fast service",
    "top tier",
    "A+ service",
    "trusted",
    "recommended",
    "super legit",
    "excellent work",
    "smooth deal",
    "great support",
    "quick turnaround",
    "very reliable",
    "professional",
    "fast and easy",
    "great guy",
    "no issues",
    "worked perfectly",
    "awesome service",
    "solid experience",
    "will return",
    "great results",
    "easy process",
    "five stars",
    "100% legit",
    "good communication",
    "super helpful",
    "very smooth",
    "quick and professional",
    "worth recommending",
    "easy transaction",
    "great work",
    "quality service",
    "dependable",
    "fast delivery",
    "honest service",
    "handled everything",
    "couldn't ask for more",
    "would recommend",
    "very impressed",
    "top notch"
]


def generate(username):
    templates = [
        f"{random.choice(starts)} @{username}. {random.choice(services)} completed successfully. {random.choice(reviews)}. {random.choice(endings)}.",
        
        f"Just finished a deal with @{username}. Needed {random.choice(services)} and everything went perfectly. {random.choice(reviews)}. {random.choice(endings)}.",
        
        f"Big vouch for @{username}. Helped me with {random.choice(services)}. {random.choice(reviews)} and delivered as promised. {random.choice(endings)}.",
        
        f"+Rep @{username}. Ordered {random.choice(services)}. {random.choice(reviews)}. {random.choice(endings)}.",
        
        f"Another successful transaction with @{username}. {random.choice(services)} done. {random.choice(reviews)}. {random.choice(endings)}."
    ]

    return random.choice(templates)


async def start_vouch(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Send the username you want a vouch for (without @)."
    )
    return ASK_USER


async def get_user(update: Update, context: ContextTypes.DEFAULT_TYPE):
    username = update.message.text.replace("@", "")
    await update.message.reply_text(generate(username))
    return ConversationHandler.END


async def cancel(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Cancelled.")
    return ConversationHandler.END


app = Application.builder().token(TOKEN).build()

conv = ConversationHandler(
    entry_points=[CommandHandler("vouch", start_vouch)],
    states={
        ASK_USER: [MessageHandler(filters.TEXT & ~filters.COMMAND, get_user)]
    },
    fallbacks=[CommandHandler("cancel", cancel)],
)

app.add_handler(conv)

app.run_polling()