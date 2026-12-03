import json
U = "https://theanchoredcompass.com/early-access?utm_source={}&utm_medium=social&utm_campaign=beta_recruitment"
AGE = "Built for adults 18+ (19+ in some Canadian provinces and territories), The Anchored Compass is an AI guide that helps you {}."
S = {
 "late": dict(
  body='"Running 20 min late, sorry!! Order me a drink? 🙏" Again.\nThe reply that writes itself: "You\'re ALWAYS late. Do you even respect my time?" It\'s fair to feel that. It still turns a drink into a fight.\nName your limit, kindly: "No worries. I can stay until 7:30. If that\'s tight, let\'s pick another night."\nCalm. Clear. No argument needed.',
  helps="set kind boundaries without starting a fight",
  tags_full="#Boundaries #Friendship #HealthyBoundaries #Communication #SelfRespect",
  tags_short="#Boundaries #Friendship #HealthyBoundaries #Communication",
  x='Your friend is running late. Again. The lecture writes itself.\nName your limit instead: "No worries. I can stay until 7:30. If that\'s tight, let\'s pick another night."\nSet kind boundaries with The Anchored Compass AI guide. Join the waitlist: {}',
  yt_title="Your friend is late again. Skip the lecture. #Boundaries #Shorts"),
 "joke": dict(
  body='"That joke about my cooking at dinner really hurt. In front of everyone."\nThe first instinct is to defend yourself: "Oh come on, I was kidding. You\'re way too sensitive." Now they\'re hurt twice.\nLead with the hurt, not your intent: "I\'m sorry. I didn\'t mean it to hurt, but it did, and that matters more. Thank you for telling me."\nHurt first. Intent second. And the fight never starts.',
  helps="say what you really feel before you hit send",
  tags_full="#RelationshipAdvice #IntentVsImpact #HealthyRelationships #Communication #Apology",
  tags_short="#RelationshipAdvice #IntentVsImpact #HealthyRelationships #Communication",
  x='"That joke really hurt." Your first instinct: "I was kidding. You\'re too sensitive."\nTry: "I\'m sorry. I didn\'t mean it to hurt, but it did, and that matters more."\nFind the right words with The Anchored Compass AI guide. Join the waitlist: {}',
  yt_title="\"You're too sensitive\" hurts them twice. Try this instead. #Shorts"),
 "silence": dict(
  body='Three days of nothing. Then: "Hey! Sorry, crazy week. Still up for Saturday?"\nSarcasm is tempting: "Oh, NOW you remember I exist?" It feels good for a second. Then it costs you the date.\nAnswer with confidence, not hurt: "Hey! Saturday works. Same place at 7?"\nSecure. Easy. And if it happens again, you\'ll know what to say.',
  helps="answer with confidence, not hurt",
  tags_full="#DatingAdvice #Dating #Confidence #Communication #SecureAttachment",
  tags_short="#DatingAdvice #Dating #Confidence #Communication",
  x='Three days of silence, then "Still up for Saturday?"\nSkip the sarcasm. Try: "Hey! Saturday works. Same place at 7?"\nAnswer with confidence using The Anchored Compass AI guide. Join the waitlist: {}',
  yt_title="Three days of silence, then \"still up for Saturday?\" #Dating #Shorts"),
 "shift": dict(
  body='"Can you cover my shift Saturday? Pleeease, you\'re the best 🙏"\nYou can\'t. And somehow the answer turns into: "I\'m SO sorry, I really wish I could, I feel terrible, it\'s just that I have this thing and…"\nA simple no doesn\'t need four apologies: "I can\'t this Saturday, but I hope you find someone!"\nOne line. Kind. Done.',
  helps="prepare for tough workplace conversations",
  tags_full="#WorkplaceCommunication #Boundaries #SayingNo #CareerAdvice #Communication",
  tags_short="#WorkplaceCommunication #Boundaries #SayingNo #Communication",
  x='"Can you cover my shift Saturday?" The guilt shows up first.\nA simple no doesn\'t need four apologies: "I can\'t this Saturday, but I hope you find someone!"\nPrepare tough work conversations with The Anchored Compass AI guide. Join the waitlist: {}',
  yt_title="How to say no without four apologies #Boundaries #Shorts"),
 "hosting": dict(
  body='"So I\'m assuming you\'re hosting Christmas again this year? 😊"\nYears of doing it alone are right there: "Of course I am. Because nobody else in this family ever offers."\nAsk for what you need instead: "I\'d love to host, but I need help this year. Could everyone bring a dish and stay to clean up?"\nA real ask. Not a guilt trip. And this year, everyone pitches in.',
  helps="set kind boundaries with the people you love",
  tags_full="#HolidayStress #FamilyBoundaries #Christmas #Communication #Boundaries",
  tags_short="#HolidayStress #FamilyBoundaries #Christmas #Communication",
  x='"So you\'re hosting Christmas again?" Years of doing it alone, right there.\nAsk instead: "I\'d love to host, but I need help this year. Could everyone bring a dish and stay to clean up?"\nFind kind words with The Anchored Compass AI guide. Join the waitlist: {}',
  yt_title="Hosting Christmas again? Ask for help, not a fight. #Shorts"),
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
