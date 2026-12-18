import json
U = "https://theanchoredcompass.com/early-access?utm_source={}&utm_medium=social&utm_campaign=beta_recruitment"
AGE = "Built for adults 18+ (19+ in some Canadian provinces and territories), The Anchored Compass is an AI guide that helps you {}."
S = {
 "budget": dict(
  body='"Let\'s do $100 a gift for the exchange this year! Everyone in? 🎁"\nYour budget says absolutely not. The sarcastic reply is right there: "Sure. Let me just sell a kidney first." It hides the real problem, and it stings your friends.\nSay your limit, simply: "I\'d love to join, but $100 is over my budget this year. Could we cap it at $25?"\nNo excuses. No shame. And it turns out you weren\'t the only one.',
  helps="say what you need without the shame",
  tags_full="#HolidayStress #MoneyTalk #Friendship #Boundaries #Communication",
  tags_short="#HolidayStress #MoneyTalk #Friendship #Boundaries",
  x='"$100 a gift this year! Everyone in?" Your budget says no.\nSkip the sarcasm. Try: "I\'d love to join, but $100 is over my budget this year. Could we cap it at $25?"\nFind the words with The Anchored Compass AI guide. Join the waitlist: {}',
  yt_title="$100 gift exchange and a tight budget? Say this. #Shorts"),
 "visit": dict(
  body='"Booked our flights! We\'ll be with you Dec 20 to 31. Can\'t wait! ✈️"\nEleven days. Announced, not asked. The sharp reply writes itself: "Eleven days?! Were you even going to ask first?" It also sets the tone for the whole visit.\nWelcome them, and name what works: "So glad you\'re coming! We can host through the 27th. Want help finding a place nearby for the rest?"\nWarm. Clear. And everyone still looks forward to Christmas.',
  helps="set kind boundaries with the people you love",
  tags_full="#HolidayStress #FamilyBoundaries #Christmas #Boundaries #Communication",
  tags_short="#HolidayStress #FamilyBoundaries #Christmas #Boundaries",
  x='"Booked our flights! Dec 20 to 31!" Eleven days. Announced, not asked.\nTry: "So glad you\'re coming! We can host through the 27th. Want help finding a place nearby for the rest?"\nSet kind boundaries with The Anchored Compass AI guide. Join the waitlist: {}',
  yt_title="An 11-day family visit you never agreed to. Say this. #Shorts"),
 "loan": dict(
  body='"Hey sis. Any chance I could borrow $500 till January? Tight month."\nAgain. And the last loan is still out there. "You still owe me $800 from last time" won\'t get it back. It just starts a fight.\nSay no to the loan, not to him: "I can\'t lend money right now. I\'d be glad to help you look at the budget, though. Dinner Sunday?"\nA clear no. Real help instead. And Christmas stays peaceful.',
  helps="say no and keep the relationship",
  tags_full="#FamilyBoundaries #MoneyTalk #SayingNo #Boundaries #Communication",
  tags_short="#FamilyBoundaries #MoneyTalk #SayingNo #Boundaries",
  x='Your brother asks for another loan. The last one is still out there.\nSay no to the loan, not to him: "I can\'t lend money right now. I\'d be glad to help you look at the budget, though."\nFind kind words with The Anchored Compass AI guide. Join the waitlist: {}',
  yt_title="Family asks for money again? Say no to the loan, not to them. #Shorts"),
 "toofast": dict(
  body='Six weeks in. Then: "My family does a big Christmas Day thing. You should come!! 🎄"\nPanic answers first: "Whoa. That\'s way too soon for me." It sounds like rejection, even when you really like them.\nSay both, kindly: "That means a lot. I\'m really enjoying this, and meeting everyone feels a bit soon. Can I take you out on the 26th?"\nHonest. Kind. And now you have a date on the 26th.',
  helps="answer with confidence, not panic",
  tags_full="#DatingAdvice #Dating #Christmas #Communication #HealthyRelationships",
  tags_short="#DatingAdvice #Dating #Christmas #Communication",
  x='Six weeks in, and you\'re invited to family Christmas. Panic says: "Way too soon."\nTry: "That means a lot. I\'m really enjoying this, and meeting everyone feels a bit soon. Can I take you out on the 26th?"\nThe Anchored Compass AI guide. Join the waitlist: {}',
  yt_title="Six weeks in and invited to family Christmas? Say this. #Dating #Shorts"),
 "surprise": dict(
  body='"Early Christmas surprise! I booked us a ski weekend. $1,200, all paid 🎿"\nYour stomach drops. "$1,200?! Without even asking me?" They meant it as a gift, and leading with anger turns it into a fight.\nThank them, then ask to plan together: "That\'s so thoughtful, thank you. I\'m a little worried about our budget. Can we plan big spends together?"\nGrateful. Honest. And next time, you decide together.',
  helps="say what you really feel before you hit send",
  tags_full="#RelationshipAdvice #MoneyTalk #HealthyRelationships #Communication #Christmas",
  tags_short="#RelationshipAdvice #MoneyTalk #HealthyRelationships #Communication",
  x='A $1,200 surprise trip, and your stomach drops.\nSkip the anger. Try: "That\'s so thoughtful, thank you. I\'m a little worried about our budget. Can we plan big spends together?"\nFind the right words with The Anchored Compass AI guide. Join the waitlist: {}',
  yt_title="A $1,200 surprise gift and a tight budget. Say this. #Shorts"),
 "apology": dict(
  body='Christmas Eve. A name you haven\'t seen in a year: "I\'m sorry for how I handled last year. I miss you."\nPart of you wants to make them pay: "Took you a whole year to say that?" That closes a door you\'ve missed.\nYou can be hurt and still open it, slowly: "Thank you for saying that. I\'m still a bit hurt, and I\'ve missed you too. Coffee after the holidays?"\nA small yes. Coffee on the calendar. And a better Christmas than you expected.',
  helps="find the words when it matters most",
  tags_full="#Friendship #Forgiveness #Christmas #Communication #HealthyRelationships",
  tags_short="#Friendship #Forgiveness #Christmas #Communication",
  x='Christmas Eve. An apology from someone you haven\'t heard from in a year.\nTry: "Thank you for saying that. I\'m still a bit hurt, and I\'ve missed you too. Coffee after the holidays?"\nFind the words with The Anchored Compass AI guide. Join the waitlist: {}',
  yt_title="An apology on Christmas Eve after a year of silence. #Shorts"),
}
out = {}
for k, s in S.items():
    def full(link, tags):
        return f"{s['body']}\n{AGE.format(s['helps'])}\nJoin the early-access waitlist: {link} 🧭\n\n{tags}\ntheanchoredcompass.com"
    out[k] = dict(
        instagram=full("link in bio!", s["tags_full"]),
        facebook=full(U.format("facebook"), s["tags_short"]),
        tiktok=full("link in bio!", s["tags_full"]),
        youtube=full(U.format("youtube"), s["tags_short"]),
        x=s["x"].format(U.format("x")),
        yt_title=s["yt_title"],
    )
json.dump(out, open("captions.json", "w"), ensure_ascii=False, indent=1)
for k, v in out.items():
    xl = len(v["x"]) - len(U.format("x")) + 23
    print(k, "X weighted len", xl, "| IG", len(v["instagram"]), "| yt title", len(v["yt_title"]))
