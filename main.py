POS={"great","thanks","resolved","happy","good"}; NEG={"bad","failed","angry","broken","refund","late"}
TOPICS={"billing":["bill","invoice","charge"],"delivery":["otp","delivered","sms"],"support":["help","error","broken"]}
def analyse(text):
    words=set(text.lower().replace(".","").split()); score=len(words&POS)-len(words&NEG)
    sentiment="positive" if score>0 else "negative" if score<0 else "neutral"
    topic=max(TOPICS,key=lambda k:sum(w in words for w in TOPICS[k]))
    urgent=any(w in text.lower() for w in ["urgent","now","failed","angry"])
    return {"sentiment":sentiment,"topic":topic,"urgent":urgent,"priority":"high" if urgent or sentiment=="negative" else "normal"}
def summarise(text):
    parts=[p.strip() for p in text.split(".") if p.strip()]
    return max(parts,key=lambda p:len(set(p.lower().split())&(POS|NEG))) if parts else ""
if __name__=="__main__":
    t="The OTP failed and I am angry. This is urgent. Please help now."
    print(analyse(t)); print(summarise(t))
