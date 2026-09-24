# Source transcript for Bret Taylor on AI agents

Extracted from the supplied Word document without correcting the text, speaker labels, or timestamps. The supplied header identifies Stripe, 2026-03-10, and duration 01:41:42. Speaker B is Bret Taylor; Speaker A is the interviewer. Recording time is not independently established.

Source filename: `2026-03-10_bret-taylor-of-sierra-on-ai-agents-outcome-based-pricing-and-the-openai-board.docx`.

The passage at 01:00:43 combines conversation with a Stripe Sessions promotion. Its promotional material is retained here but excluded from the digest.

## t000001

*[00:00:01]*

[00:00:01] Speaker A: Brett Taylor is the ultimate Silicon Valley veteran. He was one of the creators of Google Maps, invented the like button, was co-CEO of Salesforce. He pushed through Elon's acquisition of Twitter when he was on the Twitter board. He's now the chairman of the OpenAI board and his day job is founder and CEO of Sierra, which is bringing AI to customer service. He's one of the smartest people I know on the topic of how AI is changing established companies. Cheers.

## t000022

*[00:00:22]*

[00:00:22] Speaker B: Cheers.

## t000026

*[00:00:26]*

[00:00:26] Speaker A: So, most important question. Have you installed OpenClaw on your work laptop?

## t000030

*[00:00:30]*

[00:00:30] Speaker B: I have not.

## t000031

*[00:00:31]*

[00:00:31] Speaker A: Or have you played with OpenClaw?

## t000033

*[00:00:33]*

[00:00:33] Speaker B: I have played with OpenClaw. I haven't bought a Mac Mini. You can put these things in virtual sandboxes for less money. It's really interesting. I mean, it's very compelling. It's probably the first — I wouldn't have predicted the first kind of broad — I don't know if consumer is exactly accurate, but maybe a hobbyist use of AI would have been this kind of semi-rogue open source project that goes through three name changes in three days. Yes, and I love it. I love everything about the chaos of it. Just because people in our circles have been talking about AI agents for consumer use and all these fancy computer-using agents, and instead you're chatting over WhatsApp with a thing on a Mac Mini that is, you know, mildly unhinged and insecure. It's just fascinating. The whole thing is fascinating.

## t000124

*[00:01:24]*

[00:01:24] Speaker A: But isn't that okay? The thing that seems to me is funny is, if you look at the landscape still in 2026, if you open a new Gemini chat or if you open a new ChatGPT chat, it's basically a blank slate. There is no memory. And then — I mean, OpenClaw people talk about the WhatsApp and Telegram integrations and things like that — but it feels to me a big part of the value is not only can it do stuff proactively, but it has memory. But the way it has memory is this super janky — it's like the movie Memento. It writes things to a markdown file and it's just writing the things to remember. And the compaction is kind of buggy. It doesn't always write down the exact right things to remember and stuff like that. But isn't it funny that you can get super polished mainstream consumer apps that have no memory at all, or this wildly insecure three-name-changes project that kind of almost remembers things by scribbling notes in the margin. And that is the state of consumer AI.

## t000222

*[00:02:22]*

[00:02:22] Speaker B: I have a probably not very thoughtful, but kind of technical theory on this. So coding agents have gone through a transformation over the past four months. The difference between if we were here in October versus now, our conversation about the future of software engineering would be materially different. And how often can you say that about a technology? And people — always in my circles anyway — you look at a coding agent and you extrapolate to other domains. You're like, could all digital tasks be like this? And the answer is obviously yes, over some period of time. But it's really interesting because I think sometimes I think the hard part of engineering is in the details, and code repos have very specific qualities. One is all the context is in one place, in files that are largely textual, not binary. And for most broad information tasks, that's not true. You're making — like when you were writing your annual letter, my guess is the sources of information were in so many different systems, data warehouses. And so it's not like it's impossible for an agent to use those things. But the idea that you can straight-line from coding agents to writing the Stripe annual letter, I don't totally buy that. Similarly, when the agents actually perform your work on a code base, there's feedback, there's compiler errors, there's often unit tests, there's integration tests, there's the history of every change ever made in a really formal format along with code reviews. So you can actually — it's almost designed for a robot. And you can self-reflect. Maybe we as engineers have always sort of modeled ourselves after robots, and now we can actually fully realize that vision. So what's interesting about it is the idea that it wrote a markdown file for memory — I think that's maybe more significant than a hack. I actually think, to some degree.

## t000414

*[00:04:14]*

[00:04:14] Speaker A: Turning your life into code, kind of.

## t000416

*[00:04:16]*

[00:04:16] Speaker B: Yeah, it's like you almost want to put everything in a file system that sort of looks like source code. Not because that's the only way these agents can work, but actually it's quite an efficient way to get a mix of context and random access memory. If you think about like a vector database, it's more random access — you have to know what to look for. But actually that's not how real memory works. There's a mix of it. So you're loading a markdown file and, as you said, compaction — all these things matter — but the messiness of it actually probably produces a more useful agent than a lot of the fancier things. And I use memory in ChatGPT and I love it. But I actually think this idea that there's a directory of just everything you've ever done is actually maybe more useful to an AI than people think. And actually, if you follow over the past couple months just this emergence of harness engineering, where you're building the harness around an agent to do work — I wonder if in the short term it might just be one of those idiosyncrasies of history. Like, mimicking a code base is actually the best way to make a general purpose agent work. And maybe over time we'll get fancier than that, but it's actually a relatively efficient harness for an agent. So anyway, maybe that's why it works.

## t000531

*[00:05:31]*

[00:05:31] Speaker A: Yeah. And it's very terminal-centric and, yeah, it's kind of backwards compatible.

## t000535

*[00:05:35]*

[00:05:35] Speaker B: You can use grep. Yeah, you don't need to make some

## t000537

*[00:05:37]*

[00:05:37] Speaker A: vector database, you know, and the AIs really know how to use all the Unix tools and so you get a lot of lift from that.

## t000545

*[00:05:45]*

[00:05:45] Speaker B: That's exactly right. I mean, you know, software engineers were notorious for making tools for ourselves first. So we just almost like bend every other domain in digital towards that domain. But the reason I brought up things like unit tests, integration tests — OpenAI did this blog post, I can't remember the engineer who did the post, but on harness engineering. And one of the more interesting parts of it was documentation. So rather than just having a single agents markdown file, they had a directory of essentially the entire product, the architecture. And they're sort of filling this out over time. And the agents markdown became sort of pointers to it. My hypothesis, having used Codex a lot — I wonder if the output of a session where you make a change to Stripe's products should be a documentation artifact in addition to code. Where the documentation artifact is actually the product manager version of John, and the code was the engineer version of John, where there's a lot in the code that is more transient. You might be fine to delete that. What was the intention? What was the PRD? What was the customer problem? That's actually the more durable asset. And I wrote this on X and one of the funniest comments was, it would be the greatest irony if software engineering agents made all of us just write documentation the whole time — just because notoriously every good engineer hates writing documentation. And now that's our job. But I don't know, it resonated with me.

## t000711

*[00:07:11]*

[00:07:11] Speaker A: How much are you AI coding? Like, you're a very prolific engineer in the old-fashioned handspun way of writing code. And so how is that — bespoke artisanal code?

## t000722

*[00:07:22]*

[00:07:22] Speaker B: Yeah, pour over. Yeah, that's a really fun way to put that. I am trying to get to a world where I'm not writing code. It's hard emotionally, if that makes any sense. I have a hard time not caring. I don't care about the assembly language produced by the compiler.

## t000745

*[00:07:45]*

[00:07:45] Speaker A: So why should you care about the code?

## t000746

*[00:07:46]*

[00:07:46] Speaker B: Why should I care about the code? I care about correctness, I care about robustness. And I think — I know intellectually I don't need to look at how the compiler unrolled this loop to verify its elegance and correctness. Yet somehow I feel that way about code. And I'm not saying the code doesn't matter, but I've been trying to force myself to not care, because I feel like I won't be a self-actualized software engineer in the future if I'm too precious about that artifact, which used to be so central to me. Right now, writing markdown files — like, maybe that's fine. It feels somewhat like a local maximum. And maybe we'll just be like, oh, of course markdown is how we work with machines. If you think about what a compiler does, there's this interesting mix of formality and informality, and if you've used Python versus Rust, sort of different ends of the spectrum. Now that you're not writing the code, I really wonder what that programming system should feel like and look like. And I don't mind chatting with Codex, that's fine. But I also think, as you imagine, all the tests that you care about, all the AI showing you demos and mockups — I wonder sort of what the future integrated development environment, for lack of a better term, will be in that world. So what I'm trying to do is force myself to not be emotionally attached to the code, which is very hard for me because that was my entire life before. I was proud of the elegance of the code that I wrote. But if I still care about the craftsmanship, what do I want? And I haven't quite visualized it yet.

## t000922

*[00:09:22]*

[00:09:22] Speaker A: It feels to me like a very interesting time in agentic engineering, because you were talking about this domain of harness engineering and people having skills and MCP and everything like that. It's always interesting when not only is the leading product in a category changing, but it's just figuring out what the categories are that we need things for — MCP or skills or stuff like that. And it's all very fast moving. And that just feels to me like a very interesting time where clearly a new way of engineering is shaking out, and 2026 is clearly not the final word.

## t000957

*[00:09:57]*

[00:09:57] Speaker B: Absolutely. And in fact, I'm growing more skeptical of MCP as a meaningful part of the future. Not that it's fine as a protocol, but it's interesting. Going back to your joke around OpenClaw just writing a big markdown file — I think it works better than a bunch of MCP servers. But going back to the point that every AI agent knows how to use grep and knows how to use all these things — I feel like this view of a multi-agent world was: you have all these agents that do tasks, like fraud detection, and another one over here for personalization, and then you make a super-agent that does all these things. And it looks really good on a whiteboard, like most elegant-looking but completely nonsensical architectures. And then you realize, if you just anthropomorphize the Stripe experience and you're like the checkout concierge — what information do you need to have, a priori, to actually make that a humane experience? And what ends up happening in these multi-agent systems is you stuff all the context in the sub-agents, and the one on top has no ability to actually not sound robotic. And then in contrast, you look at something like OpenClaw — it's just a bunch of markdown files and the memory kind of feels right, even though it's a little bit kludgy. And similarly, if you go back to my arguments about a source-control-like repo, it has so much context. So it's not like you just have the myopic view of the file you're editing — it really has some expansiveness. My sense is, as we're making true agents over time, the way we think about context and how that context is shared so that the agent that's orchestrating it actually understands what's behind all these APIs and why — and the history — will maybe look a little bit more like OpenClaw and less like MCP over time. And I think these agents need a lot more context than what MCP affords.

## t001154

*[00:11:54]*

[00:11:54] Speaker A: Yes. One thing we've noticed is there's a bit of a "what's old is new again" phenomenon where with this agent commerce stuff that's happening, we actually built the APIs for this like 10 years ago as part of — do you remember that wave of social shopping that was like, for a while, buying on Instagram, buying on Twitter? Yeah. And it didn't quite happen for a few different reasons at the time, but the concepts are very similar — that you want some action at a distance, you want to be able to go kind of manipulate stuff off-site. And similarly, I think Patrick has wanted for the longest time in Stripe the ability to just SSH into your Stripe account. You're like, what do you mean? It's like a very ergonomic way for developers to work — you just be able to log into your Stripe account and you have a command line there and then you can list out all your payments, or you can tail the

## t001245

*[00:12:45]*

[00:12:45] Speaker B: payments log, or you want tail and pipe and graph.

## t001249

*[00:12:49]*

[00:12:49] Speaker A: And of course, now we're building that because it's much more relevant in the agentic world. But I find somehow, yeah, all the agentic stuff is also bringing back — I don't know if you have this experience as well — it's bringing back a lot of ideas that you might have had before.

## t001302

*[00:13:02]*

[00:13:02] Speaker B: Well, it is, because to some degree the elegance of Unix, which has sort of been the basis of why everyone wants SSH — and like the curl command that was famously on the Stripe homepage for people who got it — it was remarkable because you could have all these tools that did something well, that was small and useful, and you could chain them to make something great. I actually wonder about the future. We've talked a lot about this. If you look at the canonical software-as-a-service application like Stripe's console — and obviously you have what consumers see, but like the configuration that a Stripe customer will log into — you would have a web app, and that's like the forms and fields and buttons and graphs.

## t001342

*[00:13:42]*

[00:13:42] Speaker A: Yeah.

## t001342-2

*[00:13:42]*

[00:13:42] Speaker B: And then you have the API, and it was typically like a REST API or GraphQL API, and you could do stuff with it. And this is how computers talked, and this is how humans used it. I wonder if the web application of the future will actually be — certainly you want a web app for the rare human who wants to sign in — but will you have an agent harness? And what I mean by that is something more than the APIs. Just like if you think about the harness that you provide in a code base — the skills, the documentation, the roles — imagine the person who's the greatest Stripe expert, who knows how to extract the most value from their Stripe account. That's the harness.

## t001423

*[00:14:23]*

[00:14:23] Speaker A: Yes.

## t001424

*[00:14:24]*

[00:14:24] Speaker B: Not the API. That's the button you click. Will that be an endpoint on stripe.com so that your agent knows how to just get the most value from Stripe? I imagine you don't care if your merchants log in. What you want them to do is drive value for themselves, drive GMV, drive payments. And so I just — what I'm really excited about is that because an API is great, APIs are awesome, but a harness is basically like, here's the instruction manual for all the Unix commands that power Stripe. That's very interesting. Yes.

## t001458

*[00:14:58]*

[00:14:58] Speaker A: And I think if you look at the shape of a lot of APIs that services have — and I think Stripe's API coverage is probably more complete than most — but ultimately it is a way to manipulate some of the highest-value business objects in the thing. Whereas actually what you want is, one, all of the data to be browsable in some kind of identically accessible or textual way, and then all of the actions to be able to be taken by agents. And it turns out there's a lot of switches in the dashboard that there's no API for. And we are all as an industry collectively discovering that.

## t001535

*[00:15:35]*

[00:15:35] Speaker B: And it might be easier — imagine being a product manager in the future. You just need to add the switch to the dashboard. You're like, yeah, it looks like a Russian submarine of switches, but who cares, right? Agents can handle it. And as long as the harness describes when to use that switch, it's easier than UI design in some ways. And that's fascinating to me.

## t001555

*[00:15:55]*

[00:15:55] Speaker A: But one funny point Dario made is it's not clear — well, there's a race between people getting their stuff accessible via agents and just desktop computer use getting better. And so it's actually not clear: will the approach be Stripe builds way more APIs and that's how your agents manipulate the Stripe account, or you just give your agent access to Chrome and a login?

## t001623

*[00:16:23]*

[00:16:23] Speaker B: Well, so actually I'll give a funny story here. So Sierra, my company.

## t001627

*[00:16:27]*

[00:16:27] Speaker A: Sorry, we'll get to Sierra.

## t001628

*[00:16:28]*

[00:16:28] Speaker B: No, no, it's fine. But there's a real funny story here. So Sierra powers a lot of healthcare companies. On the healthcare payer side — health insurance.

## t001636

*[00:16:36]*

[00:16:36] Speaker A: Well, not their API quality.

## t001638

*[00:16:38]*

[00:16:38] Speaker B: Well, so first of all, actually pretty sophisticated engineers at these companies — I really enjoy working with them. So you end up with Cigna, Blue Cross Blue Shield on the healthcare payer side, insurance. Then you have healthcare providers like Sutter Health, which we work with. Then you have revenue cycle management — so like R1. Revenue cycle management basically helps providers get paid by the insurance companies. And then you have a lot of other people in the middle — pharmacies, PBMs — and they all call each other. So like a healthcare provider has to call a payer because a procedure happened and they have to get paid. So we have payers with AI agents that pick up the phone.

## t001715

*[00:17:15]*

[00:17:15] Speaker A: Oh sure.

## t001716

*[00:17:16]*

[00:17:16] Speaker B: And we have providers that have AI agents that pick up the phone and make phone calls. We have revenue cycle management companies that make outbound calls. To do it, we've already had —

## t001724

*[00:17:24]*

[00:17:24] Speaker A: Do they switch to the agent language?

## t001726

*[00:17:26]*

[00:17:26] Speaker B: They don't. We've done English over the publicly switched telephone network. So you have TCP/IP, and English over PSTN. And it goes — I mean, it sort of reinforces, I guess, Dario's point, which is you can engineer all these fancy protocols, but the rails that are already there already exist, and English is spoken by all AI agents, and the publicly switched telephone network has been around for 100 years, and it all works, which is fascinating. So you have all these fancy MCP things and we're doing like English over PSTN. So on one hand, I actually agree with the principle that one of the powerful parts about AI, with its ability to do text, do audio, and — I'll say I'm not sure how you qualify computer use, but you can call it a form of image recognition and manipulation. Certainly that's useful, because you get to the point where you don't need to fully finish the last mile to get value. The thing I'd say though, going back to talking about all the actions and they're just not all in the product, all the APIs don't exist — these visual interfaces were designed for us. Think of — I mean, Stripe is sort of, I think, famously one of the few enterprise software companies with good design for a long time. And like the Stripe dashboard is really elegant, right? And most enterprise software, you can't say that about their dashboards. I don't think the ideal agent harness will be that elegant because it's optimized for something else. It's optimized for the context that you need to perform complex multi-step procedures on behalf of a person. And my guess is it's just very different. And I think seeing the way you write a harness for a software coding agent is just so different than the way you do UI design. So I'm certain that it's great that you can click around a green screen — or, whatever, that's an oxymoron — type around a green screen or click around a legacy on-premises enterprise software system. I think these harnesses will be really good. And I wonder, is there a world two years from now where Stripe's ability to work with the agent that manages commerce for a direct-to-consumer e-commerce company — will that be one of the ways you're evaluated? And in fact, if your harness, for lack of a better word, is not compatible with the way their agents work, you're actually not compatible with them. And I'm not sure that's right. So I think it's great that these things are backwards compatible. It's great that our agents have spoken over the telephone already in English.

## t002001

*[00:20:01]*

[00:20:01] Speaker A: That's really funny.

## t002003

*[00:20:03]*

[00:20:03] Speaker B: But I don't think it's the long-term future, because there's so much value that you can provide. Put it another way: the agents using a sophisticated application harness can just do a lot more, and do a lot more with higher fidelity.

## t002015

*[00:20:15]*

[00:20:15] Speaker A: Yes. Well, we should get to Sierra because you see a lot of real-world AI adoption. So maybe start by granting us what Sierra is. The business has scaled very quickly. So what is one of the latest metrics you can share, because they keep changing from month to month as you guys grow?

## t002030

*[00:20:30]*

[00:20:30] Speaker B: So Sierra — we help companies make AI agents for their customer experience. So if you have a big phone line, these AI agents can replace your IVR system and just pick up the phone. If you have a digital chat system, an AI agent can pick it up. You don't need to wait on hold. These agents can not only answer questions, but take action on your behalf. We work with healthcare companies like Cigna. We just did a great case study with SoFi and I'm really proud that we raised their net promoter score by 33 points, just because it's just so delightful. It's really fun to see all these different brands across a wide range of industries get so much value from their agent. We're the leader in the space. Like, you talked about the metrics — we reached $100 million in ARR in 7 quarters, $150 million in 8 quarters. We're around $165 million now, one month into our next quarter. So growing really rapidly, and really proud of the momentum that we have.

## t002127

*[00:21:27]*

[00:21:27] Speaker A: That's super cool. What is the typical adoption? Are people using it for email, chat support? Because that's the easiest modality. Do they adopt it for everything including phone and stuff like that?

## t002139

*[00:21:39]*

[00:21:39] Speaker B: It's changed a lot over the past two years, but I'll say the median customer — and I'll describe some interesting outliers which I hope are sort of glimpses of the future. So most will start with one channel and a few use cases. At a lot of healthcare companies, phone remains the dominant channel. So say, hey, for a few types of phone calls, let's have the AI agent take them and see how it does. Do people like it? Are people comfortable with it? Does it lower our cost? Does it raise whatever metrics? Usually it's customer satisfaction, and does it work more effectively? So for example, for a car insurance company it'll be like first notice of loss — I got a fender bender. And that'll be the typical way you start. For a lot of more digitally native companies, they'll start with chat, and kind of similar. But almost all of our clients will do both. So SiriusXM — if you call them on the phone, their AI agent, Harmony — which I love that name for SiriusXM — will pick up the phone. And if you go to their homepage and you see the chat, that's also the same agent. So the neat part — I think it's pretty neat because you have literally all of your, I'll say, customer experience team, or whatever you might call it at your company — they can spend all their time on one thing.

## t002251

*[00:22:51]*

[00:22:51] Speaker A: Yes.

## t002252

*[00:22:52]*

[00:22:52] Speaker B: And it actually works over WhatsApp. It can work online, it can work in your website, work in your mobile app, it can pick up the phone. That's a pretty big change. A lot of our clients, when we start working with them, they'll have like a digital team and a call center team and all these different teams. And we've kind of gotten to the point — because we've digitized the last remaining analog channel, which is the telephone — those are all unified. When I talk about sort of a glimpse of the future, we have a few really ambitious customers like Rocket Mortgage — great Detroit company — they own Redfin, they bought a mortgage services company called Mr. Cooper. If you go to Redfin, you can search for a home using an AI agent. If you go to Rocket.com, you can originate a mortgage with an AI agent, and you can service that mortgage, so

## t002333

*[00:23:33]*

[00:23:33] Speaker A: it becomes a product usage rather than

## t002335

*[00:23:35]*

[00:23:35] Speaker B: just customer service — really end-to-end sales and service. And I think that's really exciting. I mean, our whole view is that if we're in 1994 and you were doing a cheeky pint about this Internet phenomenon,

## t002347

*[00:23:47]*

[00:23:47] Speaker A: that would have been fun. I was a bit young, but yeah,

## t002349

*[00:23:49]*

[00:23:49] Speaker B: yeah, I would have had my Nirvana shirt on. We would be talking about like, look, this is like your digital front door. Or maybe we wouldn't have had the prescience to say that. But we would be on the information superhighway — I'm the information superhighway. And I think the same is true of most companies. AI agent — singular, there are lots of agents, but the one with your brand at the top that your customers interact with is special. And that's the one we're trying to power for companies.

## t002417

*[00:24:17]*

[00:24:17] Speaker A: So using this — like, what a customer is built on Sierra — your aspiration is that it just becomes sometimes the primary way people deal with the company.

## t002427

*[00:24:27]*

[00:24:27] Speaker B: I think a company's AI agent will be the vast majority of their digital interactions. And I think digital has come to include the telephone, and that's sort of a big shift because we think of that differently. And that's a huge change, just because the bigger shift — so customer service, which is one big part of what we do but not the only thing we do, has traditionally been thought of as a cost center because it's really expensive. So I'm sure you have people answering the phone for your clients, and depending on where they're located and how well-trained they have to be, like how simple is the case — it can cost $10, $20, it can be much less if it's a simpler case. And you have some customers who pay you millions of dollars and you'll answer the phone anytime they call, and you might have one that has not even started monetizing yet and you might want to call them, but there's a limit to literally how much you can afford to talk to that person and still have a profitable business. I always joke it's probably easier for you and me to call Sundar than to get Google customer service on the phone.

## t002528

*[00:25:28]*

[00:25:28] Speaker A: It's very hard to get Google customer

## t002530

*[00:25:30]*

[00:25:30] Speaker B: service on the phone. But it's not because they don't like you. It's just, if you think about the average revenue per user of Google, they literally — I mean, they just can't afford to do it.

## t002539

*[00:25:39]*

[00:25:39] Speaker A: Yes.

## t002540

*[00:25:40]*

[00:25:40] Speaker B: So now if you take that $10 or $20 phone call and you make it 10 or 20 cents, and over time 1 to 2 cents, all of a sudden not only can you afford to provide a great customer experience to more people — even less profitable customers, or in lower-margin businesses — which I think is very exciting. So it's like not just doing what you did before, but new — you can

## t002601

*[00:26:01]*

[00:26:01] Speaker A: provide better customer service.

## t002602

*[00:26:02]*

[00:26:02] Speaker B: You really can. And then just think about running like a subscription business where you care as much about customer acquisition as you care a lot about churn, because that's how your lifetime value equation works. And you think about, okay, if I had a budget for how much I spend on service and now I can do 100x more conversations than I could before, can I actually reduce my churn rate? Can I improve lifetime value? And then the interesting thing is then you realize that, wow, all of my competitors have access to the same technology.

## t002629

*[00:26:29]*

[00:26:29] Speaker A: Yes, yes.

## t002630

*[00:26:30]*

[00:26:30] Speaker B: And they're saying, okay, what are my competitors going to do to actually take my customers away from me? And then that's when you start to get things. Like, the ATM machine didn't actually reduce bank branches because some bank had the great idea of I'm going to put different people in this branch, it'll generate revenue. And all of a sudden it wasn't job displacement, but something completely different. So I think the exciting part in our world is you're taking something that was just so, so, so expensive that people like literally hid their phone numbers so people couldn't call them. And you're making it inexpensive and delightful. And everyone — the thing I'm excited about is like the second and third order effects are going to be really interesting and very hard to predict. And that's pretty exciting.

## t002714

*[00:27:14]*

[00:27:14] Speaker A: I want to come back to this idea of the agent as the UI because I found it really interesting. Like, we talked about this a bit in our annual letter in the context of agent e-commerce, where again, I think people pitch too much of the end state of fully autonomous, the robots just choosing a few. And the point we always make is let's just start with not having to fill out the web form. No one likes filling out forms on the Internet.

## t002734

*[00:27:34]*

[00:27:34] Speaker B: Speak for yourself.

## t002736

*[00:27:36]*

[00:27:36] Speaker A: I wonder, just — will using websites have been actually a bit like the fax machine? We used to hum emails over the telephone lines as a way of transmitting information. Or — I wasn't working for this, but there was an era of voicemail memos. Were you ever in the working world for that?

## t002756

*[00:27:56]*

[00:27:56] Speaker B: Some still do this, where they do.

## t002759

*[00:27:59]*

[00:27:59] Speaker A: But companies will blast a voicemail memo to employees at the company, and that's a way of distributing information. And all these things are very moment-in-time. And maybe navigating websites and filling out forms was a bit of a moment in time. Is that how you see things playing out?

## t002814

*[00:28:14]*

[00:28:14] Speaker B: I don't know. It's interesting because if you look at the past few iterations of technology, you had the PC revolution, then you had the Internet and the browser, then the smartphone came out and the tablet. And I was more optimistic about tablets than sort of the way the world turned out. You know, I see more tablets on airplanes, but like, I don't — you know, I'm guessing if I walked around Stripe, I would see very few tablets.

## t002839

*[00:28:39]*

[00:28:39] Speaker A: Yeah.

## t002840

*[00:28:40]*

[00:28:40] Speaker B: And similarly there's more smartphones than people, but there's still about 2 billion PCs in the world. And I think it peaked some number of years ago, but it hasn't gone down as far as I know, and I haven't tracked this. That's interesting, right? We sort of added to our digital world. But I think perhaps a more interesting metric is, for like you and me, what percentage of emails were sent through each device. And certainly from 2010 to 2020, most of the world might have transitioned from, like, percentage of email on desktop to smartphone significantly. And so it's almost like market share of digital interactions, which I think is a really interesting way to think about it. And certainly as you think of like Stripe's business, like where does commerce originate? And you saw that move to mobile. But it doesn't mean that people — it's actually a very big — you wouldn't want to eliminate the PC commerce business. That would actually be catastrophically bad. And so then you look at AI agents, and I believe for most businesses it will be their primary digital interface, and it's because it works over WhatsApp and it works over the phone. If smart speakers make a comeback, they'll work over smart speakers, which they may now.

## t002950

*[00:29:50]*

[00:29:50] Speaker A: Speakers were just too early.

## t002951

*[00:29:51]*

[00:29:51] Speaker B: Yeah, well, it's like, ask for the weather — just turns out to be like not the biggest market in the world. But now.

## t002956

*[00:29:56]*

[00:29:56] Speaker A: Set a timer.

## t002957

*[00:29:57]*

[00:29:57] Speaker B: Set a timer. I mean, it's amazing they made that much money off a timer-setting speaker. And so like, it is very future-proofed because it's fundamentally conversational. But maybe it's like going from punch cards, mice and keyboards, touch screens, now voice and chat, and probably 3D immersive at some point. Does it just sort of add and make the other ones less important? Is probably the way I think about it. I do wonder if we'll see the end of the smartphone at some point. It doesn't seem anywhere close to right now, but it is interesting. I mean, I think most people don't love how much we're sort of addicted to staring at this glowing screen. On the other hand, you can't talk to TikTok — it's fundamentally visual. But I wonder if there's a world where you could actually be really productive without such an invasive device on your body.

## t003051

*[00:30:51]*

[00:30:51] Speaker A: Yes.

## t003051-2

*[00:30:51]*

[00:30:51] Speaker B: And if that's the case, can it offer an opportunity to sort of like unwedge some of the addictive properties of these technologies and get a lot of the benefits from it? Because at least for me, I think all of us are so connected you sort of end up like, I'm gonna check my email, and then like you're like, where have I been for the past hour? And the fact that we actually have technology that affords that kind of innovation now, I think is quite interesting. So I don't know what the future is, but I'm very excited for it. I know it sounds really cheesy, but I sort of feel like we've now changed the ingredients available and we have a lot more recipes we can cook, and I think that's very exciting.

## t003126

*[00:31:26]*

[00:31:26] Speaker A: Yeah, I agree with you. I'm excited for not having to look at a screen for as many things, for a variety of reasons. When a customer installs Sierra, I know there's a significant customer satisfaction component as well as cost, but I'm curious, what kind of cost difference does it make? And maybe relatedly, when a customer is fully deployed, what kind of mix do they see between queries fully resolved agentically and things that end up having a human — who is presumably somewhat AI-assisted — but just what does a normal equilibrium look like there?

## t003201

*[00:32:01]*

[00:32:01] Speaker B: Yeah, it turns out most of our clients have pretty different priorities, so some are very focused on cost savings. And you can automate very, very high percentages of your cases. There's a company called Ramp that's a really impressive tech firm.

## t003218

*[00:32:18]*

[00:32:18] Speaker A: We had Eric just here.

## t003219

*[00:32:19]*

[00:32:19] Speaker B: Oh, that's great. Well, they're automating 90% of their cases. They're really sophisticated, though, because they're like, you know, they're basically getting in front of cases before they escalate. But I think it's kind of an example of just a really fantastic company implemented really well. And you can see anywhere between 70 and 90%, which is really incredible. The interesting thing, though, is there's counterintuitive effects to it. The cases that do make their way to your customer service team can end up more complex — sort of by definition, what's called average handle time will actually go up. And we heard from one of our clients that actually their satisfaction of their call center agents went way up too, because it turns out it's way more fulfilling.

## t003303

*[00:33:03]*

[00:33:03] Speaker A: Totally.

## t003304

*[00:33:04]*

[00:33:04] Speaker B: To solve a hard problem.

## t003305

*[00:33:05]*

[00:33:05] Speaker A: Have you tried plugging it out again?

## t003307

*[00:33:07]*

[00:33:07] Speaker B: Exactly. The other one — we had one retailer whose volume, total volume, went up almost as much as they saved from the AI agent. Jevons' Paradox — it was a form of that. So, you know, if you've used a chatbot from three years ago, they were really annoying. Like, no one — like three years ago, if you said, like, do you like chatbots? There was like zero people who would say yes.

## t003332

*[00:33:32]*

[00:33:32] Speaker A: It's so funny that there was a Silicon Valley wave of hype around chatbots. It was even earlier than that — it was like 2018 — it was like pre-LLMs, pre-transformers.

## t003339

*[00:33:39]*

[00:33:39] Speaker B: Yeah, they were just like multiple choice machines or something. It was just the worst products of all time. And so replacing it with something that was like a delightful way — people are like, I'm going to talk to this thing a lot more. So they ended up keeping their costs — didn't really go down, but their volume of customer conversations went up 2 or 3x. And the CEO was incredibly happy about it. They were like, we're now actually listening to our clients. So it sounds funny, but it's a little bit of a choice how much you want to drive cost savings with AI versus other metrics. Most of our clients are interested in the top-line metrics. If you could save $10 or save $1 and improve your net promoter score and competitive positioning by a meaningful amount, everyone in the world would choose the latter. So that's the interesting thing going on right now, because again going back to it — it was in 1994 and we're hawking websites on this podcast. I think if you were to go to a major bank and say if you launch a website you're going to have a competitive advantage against every other bank — with the benefit of hindsight, that would have been overpromising. The correct thing to say was if you don't launch websites, you have

## t003455

*[00:34:55]*

[00:34:55] Speaker A: to have a website.

## t003456

*[00:34:56]*

[00:34:56] Speaker B: And so this technology is broadly available. And so as a consequence you can't just sort of like launch in all parts of AI — not just arbitrage — you can't just launch AI, absorb the cost savings, pass it on to shareholders. Unless you have a monopoly.

## t003511

*[00:35:11]*

[00:35:11] Speaker A: Yes, yes. In most businesses it's a consumer surplus.

## t003515

*[00:35:15]*

[00:35:15] Speaker B: Exactly. So you either are going to lower prices — but I think that's why it's an overused analogy. But the ATM bank branch thing is really interesting because if every single company in an industry has access to technology, I would say it's an imperative, not a competitive advantage. And the more interesting — I would say — board discussion is when everyone adopts the obvious things: customer experience, customer service, software engineering, legal — just pick the ones where there's off-the-shelf solutions available. Now what will the industry look like? And my guess is you could ask ChatGPT to think, and my guess is there's some really interesting second-order effects. And when you have competitive markets, you're going to end up investing, lowering prices, whatever it may be. And that's the thing — I don't think it's talked about enough. And I actually think that we just — it happens with every technology change. You project it through the lens of what you're doing today and you don't take into effect — it's like a multiplayer game that we're all in right now.

## t003614

*[00:36:14]*

[00:36:14] Speaker A: Yes.

## t003615

*[00:36:15]*

[00:36:15] Speaker B: And that's fascinating to me. And so the change is disruptive, but I think it's going to be — like, I'm very excited for the next few years as the world absorbs the technology and we start getting to some of those second and maybe even third-order effects.

## t003629

*[00:36:29]*

[00:36:29] Speaker A: What is the most impressive AI adoption or kind of AI-native behavior you've seen from a client?

## t003636

*[00:36:36]*

[00:36:36] Speaker B: Oh, that's a really good question. I'll probably say Rocket, where we have a really great relationship. I think Varun is their CEO, Shawn Malhotra is their CTO. Two people who really are, I would say, not only just curious about AI, but very interested in transforming the home ownership experience with AI. And I don't know, like when you got your first mortgage, but it's like super — it's very intimidating.

## t003705

*[00:37:05]*

[00:37:05] Speaker A: And it's not a modern process.

## t003707

*[00:37:07]*

[00:37:07] Speaker B: It's not a modern process. They literally call it mortgage folders for a reason — like, it used to be a folder. And for me, it's an example of a company trying to transform an industry. And the reason I brought it up in the context of our last question is it's not just saying how can we take AI to do this, but it's like if you were to think about the homeowner experience — it's from searching for a home on Redfin all the way through servicing it — and you had AI available, what would the ideal experience be like? And that's really interesting to see Rocket with their acquisition strategy too, kind of like integrate that experience. And that's what I'm excited about. I think there's an opportunity for CEOs in industries like that to have a bold vision of what the future could be. And you know, going back to my point — imperative, not competitive advantage — it is a kind of advantage right now. So if you imagine — I haven't tracked the market share of all the big US telcos, but if you look at T-Mobile, Verizon, AT&T and you tracked over the past 10 years — you end up with surges in market share growth. The iPhone came out, you ended up with 5G, and you end up with these things where — but my impression of the industry is you end up with these sort of moments that drive market share and then it ends up at an equilibrium. I think that — so what's interesting about it is like the iPhone moment for telecommunications companies, like SoftBank in Japan — this is the moment where perhaps if you have a competitive equilibrium, you can absorb this technology, use it, and you'll have this window where you can actually

## t003841

*[00:38:41]*

[00:38:41] Speaker A: shuffle the deck — technology that shakes the competitive equilibrium.

## t003845

*[00:38:45]*

[00:38:45] Speaker B: Yes, exactly right.

## t003846

*[00:38:46]*

[00:38:46] Speaker A: You definitely notice that.

## t003847

*[00:38:47]*

[00:38:47] Speaker B: Yeah.

## t003848

*[00:38:48]*

[00:38:48] Speaker A: So you talked about how coding is such a domain that is suitable to AI because all of the context you're working with exists in the repo, it is in text, it's kind of neatly organized to be executed and read by humans. And so there's kind of a good match there. The problems that customer service agents deal with are not of that character. And so how do you actually smoosh everything into a format where your AI agent can answer it?

## t003928

*[00:39:28]*

[00:39:28] Speaker B: Yeah, we spend a lot of time thinking about that. To some degree, one of our engineers called it almost like we're creating a domain-specific language for specifying customer experience. What is the mechanism of specifying it? We use this metaphor we call journeys, which is: what is a customer journey end to end? And what does the agent need to be successful in that journey? What tools does it need to access? What information does it need to access? And if you think about the capabilities of an agent — like skills in a coding agent — you'll add different capabilities over time as the customer is talking to you. The key thing that's been a breakthrough — that is probably not surprising to the technologists listening to this, but has been a huge difference between those crappy chatbots of four years ago — is the reasoning capabilities. I think we had one client who had acquired three companies and they had three identity systems, three CRM systems, three of everything. And so they had this big IT project where they were going to unify all those systems. But I was like, why don't you just have the agent go into all three of them and just think? And they're like, well, what if there's duplicate data? What if the data conflicts? They're like, you know, that's going to fool us.

## t004044

*[00:40:44]*

[00:40:44] Speaker A: Sensor fusion.

## t004045

*[00:40:45]*

[00:40:45] Speaker B: And I was like, well, what does a person do? Like, well, they kind of think about it. And I was like, let's just do that. And that's the interesting thing about these AI agents — they actually have basic, humane, basic reasoning — not superhuman ASI — and that turns out to be the huge breakthrough in customer experience. The other interesting thing is the innate knowledge of the LLM. You don't want an AI agent to hallucinate, obviously, but Sonos is one of our clients. Do you have a Sonos speaker at your house?

## t004117

*[00:41:17]*

[00:41:17] Speaker A: You probably have had.

## t004119

*[00:41:19]*

[00:41:19] Speaker B: If a Sonos speaker ever breaks, it's never the speaker, it's always Wi-Fi. That's what I've learned, and it's always true of me too, right? There's always some Wi-Fi — you know, if you wanted to make an agent to help you with your Sonos speaker, you obviously can give it all the manuals for all the speakers, all the technical specifications, you can give it the device telemetry, all the stuff you need. Do you really need to give it the history of Wi-Fi? Well, now it turns out large language models have encountered every possible Wi-Fi problem. So why does the Sonos AI work so effectively? Well, it knows a lot about Wi-Fi in addition to all the Sonos things. And if you look at any given AI agent — yes, all of the — it turns out being trained on all of human knowledge is actually useful as a starting point for a lot of tasks. And I think that's been the big breakthrough. So how do you give it all of its knowledge? Well, first we've built, I think, the best platform in the market to do so, where you can really narrow the guardrails for regulated conversations, widen them for less regulated conversations. But the fact it starts with knowledge of obscure Wi-Fi idiosyncrasies turns out to be the greatest breakthrough of all time.

## t004221

*[00:42:21]*

[00:42:21] Speaker A: Have you had the opposite problem where the customer's problem domain mostly doesn't exist on the public Internet? You know, it's like we provide the drill bits used in deep sea oil drilling and it just turns out there's nothing on Reddit about that.

## t004235

*[00:42:35]*

[00:42:35] Speaker B: Yeah, 100%. And we work with this medical device company and it's a deep cut of human knowledge and you can train it all on that. In fact, we do a lot. One of the things you want to be really careful about — if you have a really well-known brand, and we work with — I want to say a third of our clients have over $10 billion in revenue, over half have over a billion in revenue. So most of our clients are actually quite well known. So one of the challenges when you're offering either sales or service or customer experience to a really well-known brand is it's harder to ground it. It's actually easier when the Internet has never heard of you and you want to make a well-grounded agent — it's actually pretty easy, because there's no temptation from the LLMs to go off script. So actually they know what they don't know. Ironically, the harder challenge is when it's a very well-known brand. It's like, no, I got this. And I'm like, no you don't — you gotta go look it up. That's actually a harder problem.

## t004329

*[00:43:29]*

[00:43:29] Speaker A: And so how do you force the LLMs — mechanically, how do you force them to not answer off the top of their head, but actually look it up?

## t004339

*[00:43:39]*

[00:43:39] Speaker B: So we use — we call it a constellation of models. So our platform, we call it Agent Studio — you essentially configure the goals and guardrails of a process. Goals and guardrails, not a sequence of steps, because you want agency, but you want guardrails around it. And within that, we'll use reasoning, but we use supervisor models to actually inspect that reasoning. If you were an AI agent in Sierra and you decide to go off script like, I got this, what would end up happening is a supervisor agent would observe your reasoning, say I think John should have actually looked up the policy here, and send it back with notes and say, actually you're not allowed to make that decision, here's the reasons why, go redo that decision. It's a really effective technique. The way I think about it — which is a little simplistic, but I think basically right — if you imagine a reasoning system is right 90% of the time but has some either guardrail malfunction or hallucination 10% of the time — it's obviously better than that. And then you have a supervisor that's right 90% of the time. If you chain them together, you get 99% effectiveness. And so that methodology of layering reasoning and intelligence has been really effective. And in general it sort of makes sense — you're basically layering compute, you're layering reasoning on top of it. What's neat about it though is we can sort of abstract that complexity from our clients. So, you know, they're sort of expressing the goals and guardrails. And we have all these evals and tests and all these other things. We can find ways to make it more and more and more robust over time. But it doesn't require you to prompt-engineer, write in all caps, or whatever the hacks that people use to get these things to be conformant.

## t004526

*[00:45:26]*

[00:45:26] Speaker A: And you started in 2022, 2023.

## t004532

*[00:45:32]*

[00:45:32] Speaker B: We launched the company on February 13th, two years ago. So I guess we're like, oh, '24. Yeah. So our two-year birthday was like a couple weeks ago.

## t004543

*[00:45:43]*

[00:45:43] Speaker A: What I was thinking as you were saying that is, did you sort of co-evolve — chain of thought and RL and some of these things that are now in the models — but did you have to build your own kind of janky version of them before they were in the models?

## t004555

*[00:45:55]*

[00:45:55] Speaker B: So, yes. Let's also talk about the weird part about building a product right now and a company right now, because so much of what we write we plan to throw out later.

## t004603

*[00:46:03]*

[00:46:03] Speaker A: Yes.

## t004603-2

*[00:46:03]*

[00:46:03] Speaker B: And it's just a very weird way to build a company. So Google's chain-of-thought paper, which preceded O1 and doing reinforcement learning on chains of thought, was out roughly when we started the company. It was an earlier paper and effectively provided sort of a substantive basis of why asking a model to explain its reasoning step by step produced more robustness. So we use chain of thought all the time, and it was like a methodology we used. And then OpenAI very innovatively came up with the idea of we could do reinforcement learning on those chains of thought, which is where O1 came from. And then most labs are doing that now. So we'd throw out things all the time. You do it and you're like, okay, the model just does this for us. Now, we work with a lot of financial services firms. We work with one bank that has a large Hong Kong business, and they speak Cantonese. And like, okay, well, we need really good Cantonese voice support. And it turns out that that's really hard and there's not an obvious model that does that. So we spend all this time evaluating all these models. What certainty would you ascribe to every voice model supporting Cantonese? Well, in three years, 100%, 99%.

## t004716

*[00:47:16]*

[00:47:16] Speaker A: Pretty close.

## t004717

*[00:47:17]*

[00:47:17] Speaker B: So we did all this work, and in fact we, I think, have the best Cantonese support on the market. Great for us. And it's a huge selling point. And it's a technology that will certainly be commoditized in three years. So a lot of what we think about, I think, is going from essentially technology innovation. Now, I think a large part of why we work with the largest companies in the world is because our technology works.

## t004743

*[00:47:43]*

[00:47:43] Speaker A: Yeah.

## t004743-2

*[00:47:43]*

[00:47:43] Speaker B: In three years, those same clients will work with us because we have the best product. And I think if you look at the early marketing for like early software-as-a-service companies, they'll explain why having multiple tenants in the same database is safe. And that was a huge part of their marketing. Nowadays, if you came and you marketed your product that way, people are like, what are you talking about? Like, I don't care what database Stripe uses. You know, I think we're just at this period where the technology is so immature. It's a very technology-forward conversation, just because people are figuring it out — just like when Netscape's business was monetized through a web server back 100 years ago. And it will evolve from being a technology-forward conversation to a product-forward conversation. So the interesting part about building an applied AI company is you can't have the luxury of waiting for all the models to catch up with your aspirations.

## t004837

*[00:48:37]*

[00:48:37] Speaker A: But you know they will.

## t004838

*[00:48:38]*

[00:48:38] Speaker B: But you know they will.

## t004839

*[00:48:39]*

[00:48:39] Speaker A: Yes.

## t004839-2

*[00:48:39]*

[00:48:39] Speaker B: So you have to have the best technology and have to be comfortable with throwing it out. Yes. And so it's a real momentum and pace of innovation game, rather than thinking of this as like precious intellectual property, if that makes any sense.

## t004852

*[00:48:52]*

[00:48:52] Speaker A: It absolutely does. But isn't this organizationally hard where if I'm the head of Cantonese Language as Sierra, my incentive and not disingenuously so I'll notice all the corner cases where the models aren't that good at Cantonese. Yeah. And obviously we saw this in prior tech waves, right, where the cloud adoption laggards were companies that had their own on prem stuff and they had a million reasons, half real, half fake, as to why cloud did not suit their business purposes. But how do you avoid getting stuck in this mode of thinking where like, oh well, their chain of thought doesn't do what we need is like the classic thing you would hear from someone within the organization.

## t004939

*[00:49:39]*

[00:49:39] Speaker B: It's a huge shift. I mean, going back to the first thing we were talking about, it's hard for me to not care about the elegance of the source code, which I think is an impediment to my fully realizing like being a software engineer in this new world. I think teams that start to treat the code that they wrote as precious, that has been obviated by a general purpose AI model will fundamentally fall behind.

## t005008

*[00:50:08]*

[00:50:08] Speaker A: Public markets deem the software industry 20, 30% less valuable than they did maybe three months ago.

## t005018

*[00:50:18]*

[00:50:18] Speaker B: A day ago.

## t005019

*[00:50:19]*

[00:50:19] Speaker A: Yeah, exactly. Very recently. And the two sides of the debate are, one, the valuations were based on what the businesses will do in 2030 or 2035, like far in the future. And just there's much more uncertainty there. And so this is deserved. And the counterargument is that it's still not the case that agentic software production is really going to build you a workday. Indeed, anthropic just installed workday very famously. Where do you net out on? Is this a rational response or not?

## t005053

*[00:50:53]*

[00:50:53] Speaker B: I think it's rational, but I think it's a bit overblown at the same time. I think it's rational just in the sense that there hasn't been more uncertainty in this market ever. And so unless you have a strong thesis about an individual company, my guess is will these companies be less valuable 10 years from now than now? I think the answer is probably yes. Will that be true for every individual company? I don't think that's true. And so if you're just thinking about a portfolio of investments, I think it's sort of an indictment of the sector more than it is an indictment of an individual company. I don't know if the value of these platforms was who could vibe code it in a weekend ever? Not that we knew what vibe coding was. My point is everyone who's ever built a software as a service application has had a hacker news comment of I could have coded this in a weekend. Like every single one. Famously, Dropbox, I'm sure you have as well. Every single product I've ever made just have. It's like a right of. In fact, if no one said that about your product, like, I'm sorry, it's not relevant, it's not interesting and obviously most of those comments were incorrect. But if you think about all the work you've done in compliance or the relationships you have with large financial services institutions, the work you do on fraud, the things under the surface that aren't the forms and fields in the web browser are actually incredibly valuable. If you think about a large software company, they'll have thousands of quota carrying account executives that represent sales capacity, which is basically a channel. And distribution turns out to be a very important part of software. There's social proof. There's the old saying no one gets fired for buying IBM, which few people say. Right now though, IBM is actually doing really well under Arvin. You want to be maybe the first health care insurance company to adopt something. There's another health care insurer who says I want to be the fifth. I want other people to prove it. There's all these network effects around these businesses and scale and moats and sort of Silicon Valley speak around them. I think the big risk is where is value in the software industry? N years from now, one risk is that more people will build than they do now versus buy, because the marginal cost of writing software goes down. I think that'll be true for some software, particularly developer platforms and things like that that are already being consumed in purchases by other engineers, little libraries or

## t005328

*[00:53:28]*

[00:53:28] Speaker A: things that already were part of a build versus buy calculus.

## t005331

*[00:53:31]*

[00:53:31] Speaker B: It shifts the balance of Absolutely. The other part of it is systems of record. So I think these systems of record have always been sort of the gravitational center of their relative solar systems and it roughly breaks down by department. So ERP systems are associated with the finance department and SAP and Oracle and Workday have ERP systems and you have Adobe in the marketing department, and you had Salesforce in the sales department, and you had ServiceNow in the IT department. And everything sort of rotated around them. And why? Well, first their database was sort of truly the system of record. So every application that wanted to interact with the data in that had to you essentially collect taxes from your ecosystem and then similarly allowed each of those systems of record company to essentially have revenue expansion opportunities to go to adjacent areas where they're all sold to the same buyer and all that. The thing that's really interesting is AI agents are actually performing valuable labor is the database and the system of record. Does that continue to be the gravitational center of each of those workflows? So I'll just take marketing as an example. The database of your customers that you use to drive sending out an email blast on Black Friday has some value. But if you had an AI agent that drove way higher, more leads for your sales team from that marketing blast, that's worth more to you than the system of record itself. Similarly, if you imagine I'll just take a CRM system and you think about the AI agent that's carving your territories if no one ever logs in to actually do it manually. All of those things have a lot of value and a lot more value than relatively speaking, than they did because they're actually performing the action. And so the real question to me is, does it upend this? I would say something that's been true for 30 years, which is all the values in these systems of record. And the way I think about it, as agents are to some degree a system of record of a process of generating a lead or auditing your financials or reviewing a contract or whatever, whatever it might be. And I don't think we've ever had a piece of software like that. And will those encoded, well, optimized processes start to have more value than the databases? I don't know. That's the case. For example, if your ERP system is your company's ledger, that'll have a lot of value. But I wonder for all these others, and my theory is the closer you get to literally the database is the value that is a ledger, the more durable it is. The closer you get to be in a system of engagement, the less durable it is.

## t005627

*[00:56:27]*

[00:56:27] Speaker A: That's a very interesting framing. Yeah. And it kind of gets back to the point you were making about the company that was looking to standardize and not have three different ERPs and stuff like that. And you're like, why just try not doing that? And I think maybe the consumer example of this is I think people have probably had the experience of you paste data into an LLM to do something with it and you know, the formatting is all messed up and the tabs and spaces don't come through and everything like that. So it's all doesn't matter, LLM doesn't care. You can just paste it, whatever and it'll work with it. And so this idea that as you say, if the system of record is important because it's your general ledger and it matters to the auditors, that's one thing. But if it was a system of record in this kind of all your data in one place way and because it was easier to build incremental software atop it, maybe that advantage is going away because the agents are fine plucking data from 10 different places.

## t005726

*[00:57:26]*

[00:57:26] Speaker B: That's roughly my view. But the bull case, I was mixed up bear and bull. I need to spend more time on Wall Street. The bull case though is I think all these companies sort of have a right to win. They're all big, they still have sales capacity, they have all these advantages, but it's a race. How fast will smaller companies build differentiated scaled businesses before the incumbents grow into this new world, but for a wide variety of well documented reasons like disrupting their own business model, it's harder. But I think your ask is, is it irrational? I don't think it's irrational. I think there's just more uncertainty now than there's ever been. And I think that's markets are telling you there's a lot of uncertainty and that's why you see sort of people recede from the whole category basically.

## t005816

*[00:58:16]*

[00:58:16] Speaker A: I feel like there's also a totally separate thing playing out here where for a long time certain companies were criticized for not taking profitability that seriously. And at some level there's just a return to normal valuation levels on like a fully loaded stock based comp baked in and everything basis. That's kind of independent of the AI thesis, but maybe just some return to again on a fully loaded GAAP basis. More normal evaluations.

## t005848

*[00:58:48]*

[00:58:48] Speaker B: Well, essentially if you look at a traditional software as a service company, the way most people model it, is you have annual recurring revenue which is basically an annuity and it should throw off that much cash every year. Then you have attrition which is subtracting from the annuity and then you have net new arrival which is adding to the annuity. Your salespeople sell software to Add to the ARR, you typically have an account management team or customer success team to keep churn down and you grow that annuity and you grow your headcount often just a little bit ahead of that annuity because you need to grow a new business. If that annuity is not an annuity,

## t005930

*[00:59:30]*

[00:59:30] Speaker A: then that math really changes.

## t005931

*[00:59:31]*

[00:59:31] Speaker B: It really changes because the whole idea of software as a service is you can, you can just slow down hiring and you become very profitable because the annuity starts throwing off cash. That's been the thesis of every private equity firm who acquires slow growth software as a service companies. If you don't assume that that revenue is going to be there two years or three years from now, your discounted cash flow analysis looks pretty different. And I don't think it's actually quite so dire in the timeframes that people think. But again, if you're asking markets are. There's all those great quotes about Wayne and I don't know, I get it, there's probably more safer sectors to invest in. But I don't think it's an indictment of individual companies. That's my point. I actually think when we first met, I doubt either of us had an extremely positive view of the future of Microsoft. At the time it was like it felt like a previous generation company. Now you look at Azure, their OpenAI relationship, all these things like what an impressive turnaround. So I think any one of these companies could do it. I think it's just. But it's more of an indictment of the market. Yes.

## t010043

*[01:00:43] Includes conference promotion and editorial transition*

[01:00:43] Speaker A: Yes. I have a lot more questions. Would you like to dig in this? Sure. Brett has been through a few platform shifts and one thing he's been pretty consistent about is being mindful of the external forces that are shaping the ecosystem you're in. He talks a lot about building with the broader wave of AI agents in mind. Stripe Sessions is our way of helping builders see that wave up close. What's changing in the Internet economy? What's actually working in production and what the next era of software looks like when agents are running real commerce workflows. It's not the usual conference fluff. It's insights into what the fastest moving companies are actually up to. So if you want to experience the next chapter of the Internet economy firsthand, join us at Stripe Sessions this April. Use the code cheekypint for 50% off a conference pass@sessions.swepe.com you talked about business models. Are you guys usage based or. Yeah. How are you innovating on the business

## t010138

*[01:01:38]*

[01:01:38] Speaker B: model front or are you we are trying to. So we do outcomes based pricing. So for a customer service context that means if the AI agent resolves the case, no human intervention, there's a pre negotiated sort of rate for that. And if we do have to escalate to a person it's free for sales, it would be a sales commission and wherever possible there's a way to align our interests with our clients. We choose it. And I'm a huge believer in this. I think the analogy of going from impression based ads to CPC ads is apt. I don't think any ad platform thinks man, think of all the impressions we're giving away for free because when you charge for something closer to a business value it's actually more valuable, it's more efficient. It's a lot more efficient. And I think the idea if an agent's outcome is measurable it's a really compelling way to both for clients obviously because it's aligned with their business but it's also quite disruptive because most I'll say legacy software companies are not necessarily equipped to do it for a variety of reasons I'm happy to go into but it's just a very disruptive model.

## t010247

*[01:02:47]*

[01:02:47] Speaker A: Yeah there's kind of a few lenses you can have on it. One is that you get more alignment like usage based is more aligned than other ways of charging and as you say it's more efficient because you're incentivized to drive the right outcomes. People also make the analogies to it's almost more correct for the labor substitution dynamics that you get or just because you have real inference costs you're going to have to do a usage based model. I mean do those factor in at all where this is just. It would not be possible almost do a fixed price contract because I would

## t010320

*[01:03:20]*

[01:03:20] Speaker B: actually argue outcomes based is pretty different than usage based. Just because. Think of it this way, if you have an AI agent that is making sales for stripe to small businesses and I told you I will sell 1/10 the number of new stripe GMV however you'd value that. But I'll use 100th of the tokens. You probably wouldn't care. You care about the value to your top line of your business. I would argue there's not a strong correlation between token usage or utilization and value. There may be but there's not always. There was that infamous. I think it was called folklore but it's this website where that Apple engineer used to put just all this Apple folklore and the site forkload.org yeah forklot door. Yeah thank You, I love it. It's like if you're an engineer, it's a fun site to go to. But there was a story about some new bozo manager asking for lines of code every day and one of the engineers wrote a negative number as a way of saying like fu to the man because he refactored a code base or whatever. I think that is the essence of why tokens are not correlated with value. They may be, but the idea that they definitely are, I don't think stands to reason. And so I think usage based is like charging for storage or something. Outcomes based is what business outcome is this agent designed to produce. And did it produce it effectively? And that is really aligning because it creates like this whole vertical alignment. So as a company, reducing your token utilization for the same outcomes is your problem, not your customers. And that's a great incentive to just drive more efficiencies over time. It means that to grow your relationship with the client, you actually have to make your product better and not just theoretically better to steak dinner, like better better.

## t010513

*[01:05:13]*

[01:05:13] Speaker A: How do you have usage based or, sorry, outcome based when you move beyond customer service where there's a clear, was this resolved or not? To product usage where people are shopping and yeah, they didn't buy a house there, but they mostly don't buy a house on most website visits. But it was a successful visit.

## t010534

*[01:05:34]*

[01:05:34] Speaker B: So it's the right question and there's not a great way to do it for every type of agent right now. And so you can all sort of like fall back to usage based, which is fine. But in that over time it's like, wouldn't it be interesting? I think AI agents should have memory. I think AI agents should drive relationships, not conversations. And it would be really interesting to say, could we make an AI agent that actually drives home ownership over time? I think that's actually. It's hard, but it's not.

## t010604

*[01:06:04]*

[01:06:04] Speaker A: Do you have a territory kind of.

## t010606

*[01:06:06]*

[01:06:06] Speaker B: I think so. I mean, even because it's hard today and we're a pragmatic company, I think it's sort of the right thing to ask though, because that's fundamentally the value the software is designed to produce. And so I think actually it's a really sort of values aligning thing. It also though changes the dynamics of a software company's relationship to its partners, to its clients. Because if you go back ancient history, four years ago, there was a really stark separation between software and implementation and usage. It was the client's accountability to use the product well, it was either your IT team or a systems integrator's responsibility to implement the software. And the job of the software company was just to make it and throw it over the wall. Obviously it's not exactly that, but that was kind of the market we were in and everyone had good intentions. But what's the saying? Success as a thousand fathers, failure as an orphan. When the software didn't go well, everyone was blaming everyone else. The client was like, I'm using it just fine. It was implemented poorly. The person to implement it was like, no, the platform's broken. The platform people would say. And it was like everyone's pointing at everyone else. What's nice about outcomes based whether or not but the client sets it up, you become more accountable to help them be successful because until they do, they can't use it. If there is some long sort of last mile of implementation creates a strong incentive for the software company to have skin in the game to just help you navigate that last mile. I think so many of the problems in the software industry are due to that lack of accountability. If you talk to any company who's ever implemented an ERP system, it's like a multi year process.

## t010755

*[01:07:55]*

[01:07:55] Speaker A: It's invading Russia.

## t010756

*[01:07:56]*

[01:07:56] Speaker B: Yeah. And you don't even remember why you're doing it midway through. You've gone through two CFOs and three CIOs by the time it's done and we're like okay with that. That's just the way software works. And so my view is just like I think AdWords sort of changed the advertising industry on the Internet, just drove it. And I think you can even pay for mobile app install now directly and truly pay for outcomes. I think it's a really positive step forward. So it's not going to be possible for everything. You have to have pragmatism. But I think it's the right way to actually have a partnership. You should share in the outcomes.

## t010831

*[01:08:31]*

[01:08:31] Speaker A: You want to wire the company to be thinking in this outcome based way. And like in your main customer service stuff you can do that in other ways. You might not be able to yet but you want people to be spring loaded to be thinking about it.

## t010840

*[01:08:40]*

[01:08:40] Speaker B: That's right. And if the whole company is incentivized towards outcomes, we're like a way better partner to work with because of it.

## t010848

*[01:08:48]*

[01:08:48] Speaker A: I mean we find this with stripe where again we have of outcome based pricing in the market.

## t010851

*[01:08:51]*

[01:08:51] Speaker B: You've always had outcome.

## t010852

*[01:08:52]*

[01:08:52] Speaker A: Exactly. Yeah, yeah. It's transactional but we find like there's a lot of uplift. We can get on just getting people more revenue and finding ways to, you know, we're sometimes hammering customers where it's like you should be accepting, you know, local payment methods for internationalization or like you're crazy not to be turning on this feature. But we really feel it because like we have the same incentive as the customer. It's like this will be revenue maximizing for both of us. I'm going to ask a very AGI brained question. I just kind of.

## t010918

*[01:09:18]*

[01:09:18] Speaker B: I'm glad we're in a second. Guinness.

## t010919

*[01:09:19]*

[01:09:19] Speaker A: Exactly. Yeah. Now we get to it, which is you described building stuff that you know you're going to throw away because the model capabilities will get there. And you're like, occasionally they are developing capabilities that you developed yourself. Isn't Sierra itself kind of shortage? Yeah, sorry, I said I couldn't resist.

## t010938

*[01:09:38]*

[01:09:38] Speaker B: No, it's the right question. You know, the short answer is I don't know. I mean the fog of war in the software industry is pretty thick right now. I really believe in the applied AI market though. I think most companies don't want to buy models or buy software. They want to buy solutions to their problem. And if you just go back to the cloud industry, why doesn't Amazon and Microsoft do everything for everyone? There's not really like a sort of by somewhat similar logic like why should any software as a service company exist when you have bigger scale all this technology, in theory they could just develop all the software and actually many of them have tried. There's actually competitors to Salesforce and almost all of the above. I think there's so much nuance in how these companies align themselves with different departments at these companies solve their very unique problems in very specific ways. That is a mix of product, not technology, but product go to market. It's an ecosystem around it. And I think a lot of that still exists because I'm not sure coding the software was necessarily the hard part. And then similarly, I actually think especially in enterprise software, how you engage with your clients really matters. And I think it turns out that GPT5 and Claude, whatever version it's on right now, or Opus, excuse me, is sold to a different buyer than like the CFO or the chief customer officer or the chief digital officer. And that seems small, but it's actually big. And so I think you tend to see software companies orient around individual buyers within companies. You tend to see consolidation around departments and around buyers. It's possible that you can go beyond those lines, but it hasn't happened traditionally. And I think the reason for it is most business users want actual solutions to their problems and they want a company that serves their unique problems in a very specific and bespoke way. So I actually am extremely bullish on applied AI. I actually think we could accelerate, I'll make one statement which is I think if we paused model development we'd still have trillions of dollars of economic value.

## t011158

*[01:11:58]*

[01:11:58] Speaker A: I totally agree.

## t011159

*[01:11:59]*

[01:11:59] Speaker B: That have yet to be realized. And I think if we had a mature applied AI market where the CFO could go buy that agent to onboard new supply chain vendors that just worked, we could actually accelerate that trillions of dollars of economic value. So I think not only am I somewhat skeptical that there will only be like two companies in the world, I actually think one of the main things impeding adoption of AI is the lack of existence of all those other companies. And so many of the startups, particularly around here in San Francisco, are basically doing relatively rote kind of tools around the AI rather than actually building agents for business processes that are boring but important and valuable. So I'm really bullish on it.

## t011242

*[01:12:42]*

[01:12:42] Speaker A: Yeah, yeah. And I guess you help companies ensure that they can always have access to the latest models, which sounds like a minor thing but like the leading model is always changing and so that's not a trivial.

## t011254

*[01:12:54]*

[01:12:54] Speaker B: I agree. And I don't know, like I'm not sure how much a long term value it is. I think it is, you know, I think your customers up to this point

## t011300

*[01:13:00]*

[01:13:00] Speaker A: the like the race is led by a matter of months, right?

## t011305

*[01:13:05]*

[01:13:05] Speaker B: Well, every single month there's a new frontier model and your customer experience doesn't change that frequently. So you're absolutely right. But I also think there's just a big product road like our clients use it to optimize their sales. And that is a product, not a technology. And it's very particular to the workflows of people building customer experience teams, building sales teams. And that's really what we're focused on. And I think those departments deserve purpose built software and I think there'll be enduring value there. But it's interesting, it's the right question to ask. I don't think we've ever lived in a world where production of software was easy and software engineering was the most scarce asset in a company and now it's the most plentiful and I don't think we've ever lived in that world.

## t011348

*[01:13:48]*

[01:13:48] Speaker A: Yes, yes, well, that kind of gets to one of the biggest conundrums in Silicon Valley right now is what'll the shape of AI productivity be And I think there's a strong sense that the AI has gotten really good and it should change the composition of companies and it should change the hiring plans somewhat. And you've seen this in some corners. Block announced their 45%, 50% AI layoff yesterday. And you have some companies not growing as quickly. At the same time, in coding,

## t011434

*[01:14:34]*

[01:14:34] Speaker B: you

## t011435

*[01:14:35]*

[01:14:35] Speaker A: see a lot of AI benefits, though you can kind of argue that either way, right? You can say engineers have gotten much more productive, therefore we should hire fewer engineers. Or you could say engineers have gotten much more productive. The ROI on a single engineer is way higher. Like we now have super engineers that we can hire, therefore we should hire way more of them, because there isn't a fixed amount of stuff for Stripe or any other company to do. And then the AI productivity story in other roles is just a bit less clear because as we've discussed, AI is kind of uniquely well suited to coding. And so what do you make of just how does the AI productivity show up? I feel like every company in Silicon Valley is trying to figure this out right now.

## t011515

*[01:15:15]*

[01:15:15] Speaker B: Well, first I think I'll go back to my why I believe in applied AI. I think the atomic unit of productivity in AI is a process, not a person. I don't think AI. I don't know if you have an assistant, but if you do, he or she might help you prepare for a podcast, might help you prepare for a meeting. He or she might also get you a cup of coffee. AI will be really good at the first two, but quite poor at the last one. So no matter of AGI, short of robotics will get you a cup of coffee. So I think it's wrong to think about AI as like sort of replacing people in addition to being inhumane. It's just sort of nonsensical because AI often sort of operates in the world of digital technologies. And I think if you go to like an example of even a mundane process in your business, like onboarding a new supplier, think about all the departments and people involved in that. There's a legal department to do a contract, there's some finance department procurement to negotiate the relationship. You probably have it that's involved to sort of onboard them into your core systems. And then there's usually a business that's response. Right now, fairly mundane, happens all the time. Let's just say you tracked what is the median amount of time it takes to onboard a new supplier and it was 17 days. Just for argument's sake, I bet you could say as a CEO of a company, I want to use AI to optimize that process and make it 17 hours or one day, and you could go through and if you had a product manager on that and optimize every part of it, I bet you could achieve that. But the hard part isn't like a person's job. It's actually all the systems and people in between it. And so I think part of the reason why I think it's been slow to get the productivity enhancement is we sort of ship our org charts as companies. Naturally, that's the natural state. There's not usually a person responsible for that process. There's the legal team responsible for the contract, there's a procurement team. So I think actually we will end up reimagining our companies with the benefit of AI. Will we actually think of our companies as a collection of processes, have people responsible then with KPIs who can apply AI? And I think I bring it up just because that's my theory of the world. I might be wrong, I might be right, but I'm not sure. Companies are set up to essentially absorb the benefits of AI efficiently right now, and we need to do that to really do so. But the bigger point, I think is that there's the paradox of, well, you want more software engineers, but on top of that, most of the world isn't just digital technology. And so I think a lot of the people in sort of the AGI community have only ever worked at like a research lab or software company. You look around, you're like, wow, AI is going to do all of this. And as they walk by the flower shop and get their coffee at the coffee shop, and you think about, like the local flower shop, like if you took all the AI in the world and gave it to that, you gave it super intelligence, like, how much would it impact the flower shop's operations? Like, maybe a little. I mean, I'm sure it would help, don't get me wrong, but someone's still clipping the ends of the stems of the flowers, arranging the bouquets and thanking you on your way out the door and congratulating you for your daughter's wedding or whatever it is. And so I think if you think about what parts of the economy can absorb intelligence really efficiently, it's certainly software. And we're seeing that already. Finance seems particularly meaningful here because so much of finance today is just digital information. And we sort of everything's in digital systems now, not even just crypto. I mean, just everything's in digital ledgers everywhere. It still doesn't touch A wet lab, it still can't do a clinical trial. You still need to get a crate from this country to that country on a ship. So as a consequence, I think I'm not sure we'll see the productivity enhancement we see in software in every sector as quickly. And then on top of that, I think companies need to stop just giving copilot to every employee and be like, we're AI now and start to think about from first principles, what are the parts of your business that have a lot of digital workflows? Where can AI have a real big impact? And how do you actually set up your company to actually have someone accountable to drive that? And that feels like a real big change management opportunity that most companies haven't

## t011942

*[01:19:42]*

[01:19:42] Speaker A: done just to push on that software engineering. I think we clearly are seeing a lot of AI productivity gains and software engineers have always loved tools and the latest tools and are just kind of headlong diving into it. Then you have stuff like you're seeing the flower shop where just stuff that requires really good robotics that we're far away from, that will take a while. What I'm talking about is there's like a.

## t012006

*[01:20:06]*

[01:20:06] Speaker B: And by the way, I might prefer a flower shop with the florist.

## t012012

*[01:20:12]*

[01:20:12] Speaker A: Totally. Yeah, yeah.

## t012013

*[01:20:13]*

[01:20:13] Speaker B: Just to say it, I'm not sure it solves. I'm not sure it solves a problem I have in my flower shop. Absolutely. I might be wrong, I might be unique in that, but that's.

## t012020

*[01:20:20]*

[01:20:20] Speaker A: I think a lot of the economy is actually white collar knowledge work, not coding. Think of finance departments, legal departments, things like that, where you should be able to see a lot of AI uplifting and a lot of AI productivity improvements. And it just feels like at current course and speed, we're not on track to get those productivity improvements.

## t012047

*[01:20:47]*

[01:20:47] Speaker B: Well, I'm not sure I'm right, but I would argue thinking about it by department rather than by processes, where it's off.

## t012054

*[01:20:54]*

[01:20:54] Speaker A: We can talk about the processes as well.

## t012055

*[01:20:55]*

[01:20:55] Speaker B: Well, hear me out though on this, because if you said I want to make the legal department more productive, so I want to make it easier to do red lines and you optimize that. But why is the contract there? What is it for? You might, if you're for example, onboarding a supply chain vendor and you have hundreds of them, you might actually say actually making an abstract technology for your legal department to redline contracts more efficient is actually a harder, more general problem than for your supply chain vendors because you might actually have very rigid rules around your supply chain. Let's say You're a CPG company and you might actually have very specific saying like, look, if you want to work with us, here's our core legal terms, here's the axes of independence. And if you want to make an AI agent to automate that contract, that's actually a much more narrow problem domain that doesn't require general purpose redlining technology. In fact, if you sort of reduce it, you could say, well, There are like 10% of our suppliers where we let them negotiate their contract, but only for this spend. Let's have them go through our legal department. The rest, let's do it all with AI. And my point on it is if you look at it through the lens of like an end to end business process, you can turn science into engineering. And I think solving legal through AI, that's a science problem. And this is my point though, which is I think people are going through department by department similarly, there's not like a person accountable for that end to end process. And the more you can narrow the domain that you're solving with AI, the more you can build a harness or a scaffolding with existing technology to actually fully automate it. And my hypothesis is most companies just aren't set up that way. That's just not how we're organized. And as a consequence, we're all optimizing our silo, we're all just installing copilot. And Copilot's great, by the way. Didn't mean to insult it, but it's not actually.

## t012252

*[01:22:52]*

[01:22:52] Speaker A: Yeah, yeah. And to be clear, that's the kind of thing we're doing where and obviously good companies did this before AI continuous process improvement. And it feels like that is the best thing to do. And I think what you're saying is there's no such thing as an AI lawyer. Instead there's improving your commercial contracting. That is a thing that you can

## t012314

*[01:23:14]*

[01:23:14] Speaker B: tangibly and even more narrowly pick one domain of commercial contracting and solve that. And I actually think those are truly solvable. And I think the companies that really think about their business that way, I think they can see the value. And again, I'll go back to the immaturity of the applied AI market is probably one of the bigger barriers right now. And my hope is that as the applied AI market matures over the next few years, we'll see kind of a step change in productivity.

## t012344

*[01:23:44]*

[01:23:44] Speaker A: Yeah, there is a canonical way to build a Silicon Valley company. You have engineering and product and design. You have this number of ratios of engineers to product managers and engineering managers. And then you have your go to market organization and you have these pipeline coverage ratios and you have the product marketers and all this kind of stuff. But I find it interesting how similar so many Silicon Valley companies are to each other because they've all learned from each other. Right? There's like a shared recipe and a shared playbook as to how to build a company and it gets tweaked. But ultimately I think it's pretty good ip, like certainly companies are much better off with it than without. How is that canonical template for building a company different post AI than before?

## t012432

*[01:24:32]*

[01:24:32] Speaker B: Yeah, it's a really interesting question. One is, I've always believed in the primacy of tech leads over engineering managers. Both Google and Facebook, where I spent some of my early career, both did this well, where in a product review you weren't just talking to a manager, you were talking to the tech lead and PM who are product manager who are building the product. Whereas if you went to companies that produced worse software, I'd notice you sort of move up the chain of the command like the military. Yes, I think that we will end up with individual tech leads who because of the existence of AI agents will become even more important. Where if you are a, I'll say product engineer trying to find the right word for it, we might invent one who has taste but didn't necessarily know css, who has infrastructure ability, meaning that you understand the basics of distributed systems and debugging and you understand your customer very deeply. With the presence of Codex, you can produce amazing results. Those people are truly worth a thousand x other people. Because it's relatively easy to find someone who's a great infrastructure engineer. Not easy easy, but like relatively finding someone with good taste, that's relatively easy. Find someone who also understands your customers extremely well. Like the nuances of the problem they're solving. Those people who can combine that will, I think end up being able to actually produce products like Capital P, valuable products with relative autonomy. And I wonder if it will change our view on generalists broadly. I've always identified myself as a generalist just because I've been both a software engineer in a suit basically. And I've gone to kind of back and forth in that world and as companies grow, you tend towards more specialization. Just because the person who's sort of the Jack or Jill of all trades ends up sort of not fitting in, there's not really a place for them because okay, well, you're not really the deepest engineer, you're not really the best designer, you're not Really a product manager. If you've been at the company for a while, we'll give you an honorary something to do. And you have to lead through influence and da da da da, could that person actually endure as one of the most valuable people at these companies? And I think, I don't know whether it's naive optimism or true, but I actually think those people who often exist in early stage startups are often the people who get sidelined, but actually in a way that actually really harms the company. And I'm hopeful that in a world of AI agents, those generalists who again I think the most important part is understanding the customer need with agency, no pun intended, and empowerment can end up more powerful in the Silicon Valley company in the future.

## t012743

*[01:27:43]*

[01:27:43] Speaker A: I think the exact same thing. It's right, the exact same thing, which is high agency, really caring about customers, just really caring, generally high work ethic, people who maybe weren't the best engineers previously or now. Those people are massively ascendant as far as I can tell, because they suddenly got the exoskeleton and they always had the ideas as to what we should be doing and this is the better way to serve the customers and everything like that. But now they have the way to make all their schemes real. I've really noticed that at Stripe.

## t012823

*[01:28:23]*

[01:28:23] Speaker B: Well, it's interesting you talked about work ethic. It's addictive right now because you can do so much with the technology. Everyone I know who's really used it works harder because it's like, wow, I could do so much. You think you're about to go to bed and you're like, should I get an AI agent to do something? Am I wasting the next 8 hours of my life? That might be a novelty that wears off, but I think it's really exciting. I'm hopeful on the product engineering design side, you end up with these hyper high agency people who really deeply care. I really like the way you said it, actually it's right. It's not just customer problems, it's like care, period. Just care can end up more empowered. And I'm curious what that means for organizational structures.

## t012914

*[01:29:14]*

[01:29:14] Speaker A: I think we have a new job role we need to invent. What roles are these people in?

## t012918

*[01:29:18]*

[01:29:18] Speaker B: I mean, hyper generalists.

## t012920

*[01:29:20]*

[01:29:20] Speaker A: Yeah, like kind of product managers, but like sometimes maybe without a product, like a minister without a portfolio, they're just doing stuff. But now they can do much more.

## t012928

*[01:29:28]*

[01:29:28] Speaker B: And it's almost like product designer, product manager, engineer. That's why I said product engineer. But that means something different. But it's interesting because we've talked about this. You end up where the grass is always greener with org structure. So you go functional organization. Okay, we're going to have engineering, product design. Let's go to business units. They're like, well, that led to silos and war and friction. Back again. That's.

## t012950

*[01:29:50]*

[01:29:50] Speaker A: Welcome to just one more reorg.

## t012952

*[01:29:52]*

[01:29:52] Speaker B: Yeah, exactly. I'm a middle manager now. And I think that it is interesting if these people become extremely important. What does it mean to organize around them? And I think it does feel like something that will end up flatter, just because of the amount of impact an individual can have. And so that feels really exciting to me. But I don't really — it sort of feels like a blurry picture right now. Enhance.

## t013020

*[01:30:20]*

[01:30:20] Speaker A: I agree, it's very blurry. It's so interesting. You were on the Twitter board during the super interesting takeover battle with Elon Musk. What are your reflections on that experience a few years later?

## t013039

*[01:30:39]*

[01:30:39] Speaker B: It was really interesting to sort of be in the public spotlight. I hadn't really experienced that in my career before. I joke like no one really cares about enterprise software. I worked for Salesforce for six and a half years. Sorry, what's the joke? I worked for Salesforce for six and a half years and I don't think my mom knows what Salesforce does. And so to have something that was not really just like a business issue or a technology issue, but like sort of in the mainstream — I realized I didn't love that very much. You know, like, I prefer enterprise software. Exactly. I'm like a builder. I like to build things and have people use them. I know it sounds sort of funny and reductive. That's what gives me joy. So the one thing I realized is the conflict of it all. However it turned out — like victory, defeat, whatever it was — it just didn't. It wasn't something that filled my bucket very much.

## t013138

*[01:31:38]*

[01:31:38] Speaker A: What do you make of the fact that in all these kind of headcount debates, Elon is now running Twitter with 80, 85% fewer people? I think Nikita Bier tweeted recently that all of eng, product, and design at Twitter is 50 people. And, you know, maybe it's really impressive. Yeah, it's been a little flaky in pockets or just at times, but mostly the service works and they have shipped new features. And I think those two statements are undeniable. But just what's your takeaway from that?

## t013210

*[01:32:10]*

[01:32:10] Speaker B: I don't know. I haven't followed as much as sort of the — like, I didn't see that tweet as an example. Do you call it tweet still?

## t013217

*[01:32:17]*

[01:32:17] Speaker A: Sorry, yeah, I'm retro, I'm old fashioned — zeet.

## t013221

*[01:32:21]*

[01:32:21] Speaker B: So I don't know about that. But I mean, it is interesting, right? Now, obviously a lot of that predated AI. But I mean, any person who's been an individual contributor engineer knows that the size of the team does not produce linearly greater outcomes. Everyone in the world has experienced that. So, you know, I think the idea of — can you actually give individuals with good taste more agency, no pun intended — I think it's always been sort of an enduring thing. What was Jeff Bezos's two pizza box sort of thing?

## t013256

*[01:32:56]*

[01:32:56] Speaker A: But then do large tech companies underrate this phenomenon? Like, do they pay lip service to small empowered teams and two pizza teams, but perhaps they should be doing more?

## t013307

*[01:33:07]*

[01:33:07] Speaker B: I think their companies largely act somewhat rationally. I can't remember who the CEO was, but it might have been the Rippling CEO, just talking about — but there's this idea of being lean and agile, and then there's like you want to capture market share and grow your product and grow your platform. And at the end of the day you can be clever but not smart. And you might be so clever to think I'm not going to have anything more than two people on these features. And if you have a competitor who maybe does something a little less elegantly but wins, who cares that you were clever with your two pizza box team or two person team or one AI agent team or whatever — whatever it is. When someone said we're going to have a billion dollar company with one person, I think they might have been right, but it's not.

## t013357

*[01:33:57]*

[01:33:57] Speaker A: You could have had a $10 billion company if you'd hired a bit more.

## t013400

*[01:34:00]*

[01:34:00] Speaker B: That's right. And I would actually argue the more specific thing is if all of a sudden for some clever reason you want to prove you can — the idea that a competitor might have 10 people and beat you is probably more likely than even having a $10 billion company. And so I think at the end of the day, when you're building a business, especially one that's in hyper growth, which successful businesses in tech tend to be, if you are too clever and austere — and going back to your point about Silicon Valley cultures all being the same — there are examples of companies that really innovated in culture. You wouldn't think of it this way, but HP: a lot of the traditional open office floor plan came from them. Facebook's laws worked at HP. Oh, I didn't know that. That's interesting. And then Google offered free food to their employees, which a lot of people did. And then Facebook — a lot of the layouts of offices all looked like Facebook for a long time. But then you have other companies working to innovate in HR and they spend all this time and energy on it. And in fact, the smart thing to do is just be like, that's not what we do. Let's just do the same old thing as everyone else, because everything is just push button — I don't need to worry about it. And so I do think it's the right question to ask for every technology company.

## t013521

*[01:35:21]*

[01:35:21] Speaker A: Yeah. After being on the Twitter board during the Elon takeover, you were then on the OpenAI board when Sam got fired. Have you considered that you are the problem? You are bringing the drama.

## t013535

*[01:35:35]*

[01:35:35] Speaker B: I came in after the drama there.

## t013537

*[01:35:37]*

[01:35:37] Speaker A: Oh, right, you joined after. Oh, sorry.

## t013539

*[01:35:39]*

[01:35:39] Speaker B: I was brought in as the mediator.

## t013541

*[01:35:41]*

[01:35:41] Speaker A: I see. Post the — okay, yeah. Okay. Your hands are clean.

## t013543

*[01:35:43]*

[01:35:43] Speaker B: Maligning my reputation here. Yeah. I wasn't actually on the other side of it, but I got a phone call — was it Saturday or Friday after? And basically my understanding was I was the person that both the existing board and Sam agreed upon to kind of help mediate the situation.

## t013602

*[01:36:02]*

[01:36:02] Speaker A: What have you learned on the OpenAI board?

## t013605

*[01:36:05]*

[01:36:05] Speaker B: A lot. I mean, certainly the most interesting part is the AI research. I've never been affiliated with a true research lab before, and that's fascinating to me. It is very inspiring. I mean, it's very easy to grow — not cynical, but you can look at OpenAI, Google, Anthropic and say, whose model scores better on this leaderboard? To actually go in and see this company where every single researcher is trying to make safe AGI, and not come out of those board meetings inspired, is impossible. It's amazing. The other thing is it's the first not-for-profit board I've been affiliated with. And that's really interesting as well, just because.

## t013653

*[01:36:53]*

[01:36:53] Speaker A: Different thing.

## t013654

*[01:36:54]*

[01:36:54] Speaker B: Well, I mentioned the fiduciary duty — you have a duty to the mission. And that is really clarifying and interesting as well, because when you're making decisions and you realize your sole duty is to ensure that artificial general intelligence benefits humanity, that's really different. It's really interesting. I've never had a fiduciary duty to a mission before, so that's really interesting to me, because I take those duties really seriously. And reflecting in a board meeting, you're making a decision and you think about it very differently through that context. And then the other thing was, because I was brought in after that crisis, there were three people on the board. On the other side of that, when I agreed to temporarily be the chairman, I was still there.

## t013739

*[01:37:39]*

[01:37:39] Speaker A: Funny how that works.

## t013739-2

*[01:37:39]*

[01:37:39] Speaker B: We had to grow the board essentially from scratch. And so that was really interesting too, just to think about — normally you add one board member at a time. This one was like, do you have a bulk rig?

## t013751

*[01:37:51]*

[01:37:51] Speaker A: We're going to build a board — put together to eat.

## t013754

*[01:37:54]*

[01:37:54] Speaker B: So you really think about, spending time with the other two board members, just really thinking about what does the composition for an OpenAI board look like? How do you represent the not-for-profit part of it? How do you represent safety? How do you represent the economic impact of AI? We're doing lots of infrastructure investments. How do we find someone with that specific type of financial expertise? And so that was really rewarding as well, just building a board — not from scratch, but effectively from scratch.

## t013824

*[01:38:24]*

[01:38:24] Speaker A: Last question. What are your AI predictions for 2026?

## t013827

*[01:38:27]*

[01:38:27] Speaker B: I think we will have some scientific breakthroughs with AI that positively break through into the mainstream press and awareness. We've already had some interesting math proofs, but I joked with one of my friends — until I can understand what the title means, I'm not sure it's going to make.

## t013849

*[01:38:49]*

[01:38:49] Speaker A: I'm not excited about N-dimensional manifold space, exactly.

## t013854

*[01:38:54]*

[01:38:54] Speaker B: And, you know, it won't quite be like the Apollo landing, but, you know, I remember the Kasparov chess match and certainly things like AlphaGo were really meaningful. Given the progress in math, I'm hopeful we have at least one moment of discovery that is inspiring, because I think a lot of the dialogue around AI right now is economic opportunities, but also what could go wrong. And I actually think one of the main things that can go right is actually discovery and science that can actually improve the human condition. So I'm really excited for it, because I think we'll contextualize why so many of us are excited about this technology in a way that sort of captures attention. So, as you said, something beyond N-dimensional manifold blah blah blah. And I feel not confident in that, but it certainly feels like the ingredients are there for that. I think we'll continue to see mainstream adoption of AI by both consumers and companies. That doesn't really feel like a prediction, but I think this will really be a year of adoption of agents, and we're certainly seeing that in Cira's customer base, but I think we're going to see it more writ large. And then you already see in ChatGPT growth really unprecedented levels, and things like Claude — you can sort of see that kind of translate over to agents and sort of the more long-running autonomous tasks. So it does feel like by the time we exit this year, can that go from a niche community to something more mainstream? It feels probable to me. And then the other thing is, I think most companies in Silicon Valley won't write code by hand. And that might seem almost — it's sort of funny that it sort of feels obvious right now, like, oh, yeah, of course, like you're just nodding like, yeah, of course, yeah, why not? But if I had said that like four months ago, that would have been a bold prediction. But I think that's really interesting just because that's such a fundamental state change. And I say in Silicon Valley because I do think it takes a while for these tools to sort of diffuse across society. Silicon Valley is insular enough that I think it will happen here, but I'm not sure it will happen through every company in the world yet.

## t014115

*[01:41:15]*

[01:41:15] Speaker A: So the year of agents across businesses, and just people finally getting their kind of Claude-style agents, and then, yeah, all code written by AI as well.

## t014123

*[01:41:23]*

[01:41:23] Speaker B: Yeah, it's a good set of predictions.

## t014124

*[01:41:24]*

[01:41:24] Speaker A: Brett, thank you.

## t014125

*[01:41:25]*

[01:41:25] Speaker B: Thanks for having me, Sam.
