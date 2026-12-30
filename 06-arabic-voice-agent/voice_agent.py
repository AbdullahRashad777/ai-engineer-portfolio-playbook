"""Arabic-first voice-agent core (stdlib only, no audio, no keys).
Normalizes Arabic text, routes intent deterministically, and refuses
low-confidence requests instead of guessing. A speech layer (STT/TTS)
plugs in front of route(); every action stays human-approved."""
import re, unicodedata
INTENTS = {
 "greeting": (["سلام","السلام","اهلا","مرحبا","صباح","مساء"], "أهلاً بيك، أقدر أساعدك في إيه؟"),
 "schedule": (["موعد","اجتماع","جدول","ميعاد"], "تمام، هجهّز الموعد وأستنى تأكيدك قبل الحجز."),
 "report": (["تقرير","ملخص","نتيجه","نتائج"], "هجهّز التقرير من البيانات المتاحة وأعرضه عليك قبل الإرسال."),
 "support": (["مشكله","عطل","صيانه","بلاغ"], "سجلت البلاغ، وفني هيأكد معاك قبل أي إجراء."),
}
def normalize(text):
    text = unicodedata.normalize("NFKC", text or "")
    text = re.sub(r"[\u064B-\u0652\u0640]", "", text)  # diacritics/tatweel
    return text.replace("إ","ا").replace("أ","ا").replace("آ","ا").replace("ة","ه").replace("ى","ي").lower()
def route(text, threshold=1):
    words = set(re.findall(r"[\w\u0600-\u06FF]+", normalize(text)))
    scored = sorted(((len(words & set(kw)), name) for name,(kw,_) in INTENTS.items()), reverse=True)
    if not scored or scored[0][0] < threshold or (len(scored)>1 and scored[0][0]==scored[1][0]):
        return {"intent":"unknown","confidence":0,"reply":"مش متأكد من قصدك، ممكن توضّح؟","needs_human":True}
    score, name = scored[0]
    return {"intent":name,"confidence":score,"reply":INTENTS[name][1],"needs_human":name!="greeting"}
if __name__ == "__main__":
    for s in ["السلام عليكم","عايز أعمل اجتماع بكرة","فيه عطل في التكييف","الجو عامل إيه"]:
        print(s, "->", route(s))
