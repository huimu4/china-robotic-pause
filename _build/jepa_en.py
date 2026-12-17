# -*- coding: utf-8 -*-
"""English body for the ZJU JEPA claim story."""

SLUG = "zju-jepa-claim-world-model.html"
TITLE = "Three sentences, 12 million views: a Zhejiang PhD claims he solved JEPA"
DESC = ("Sun Junhan says he has 'completely solved' JEPA, the architecture Yann LeCun pitches as the road past "
        "large language models. There is no paper or code yet, but two strangers have already rebuilt it. What "
        "is real, what is not, and why robot builders should care.")
KICKER = "News analysis · Dec 17, 2026"
LEDE = ("The claim arrived as a tweet, not a paper: JEPA is solved, the multimodal era is coming, the code will "
        "follow. Four days later the weights are still unpublished. The prior work behind the claim is real, "
        "and so is the gap between a 10-million-parameter demo and a replacement for the LLM.")

BODY = r"""
<p>At 22:39 on December 13, a first-year computer-science PhD student at Zhejiang University named Sun Junhan posted three sentences on X. “I've completely solved JEPA. A new era—the multimodal era—is coming. I will open-source it.” Chinese tech media picked it up the next day. By December 17, screenshots showed 11.9 million views. In the first 24 hours, one outlet counted 7.3 million views, 24,000 likes and more than 3,800 reposts.</p>

<p>Yann LeCun, the Turing laureate who proposed JEPA in 2022 and has spent years arguing that large language models are a detour, showed up in the replies. He left an emoji, then wrote: “He contributes to them. We'll see the results.” That is about as much endorsement as the claim has received from anyone with a stake in the architecture.</p>

<p>As of December 17 there is no paper, no code and no weights. Sun first said the weights were “too dangerous” to release, then promised a demonstration video “next week” and a paper he wants to call “Real Intelligence”. His external advisor, Zhao Hao of Tsinghua University, wrote on WeChat that the direction is right and that the work is state of the art on many benchmarks — while conceding that the affair had “occupied too much public attention”.</p>

<p>So the accurate label is a claim, not a result. But it is not a cold claim. It sits on two preprints, and within two days two strangers had built their own versions of the mechanism from the fragments Sun had published. That is the interesting part: not whether a PhD student has beaten Meta and OpenAI to the next paradigm, but what his fragments already do, and what they still cannot.</p>

<h2>What JEPA actually is</h2>

<p>A conventional language model is trained to predict the next token. Do that at enough scale, over enough text, and the model learns to write, reason and call tools. JEPA — joint-embedding predictive architecture — changes the target. It encodes a scene into a representation, then predicts the representation of a future or missing state, rather than reconstructing the pixels or words in between.</p>

<p>LeCun's standard example is a glass pushed off a table. A generative model that wants to render the next second has to simulate every refraction, every shard and every drop. A person who has seen a glass fall does not. JEPA bets that the useful part of intelligence is the abstraction — object permanence, gravity, causality — and that predicting in that space is cheaper and more transferable than predicting surfaces.</p>

<p>Meta has built the family in public: I-JEPA for images, V-JEPA for video, and in June 2025 V-JEPA 2, a 1.2-billion-parameter world model pretrained on more than a million hours of video and then adapted with robot interaction data. The pitch is straightforward. If a model can learn physical dynamics from ordinary video, robot training stops depending on expensive teleoperation, and control stops requiring the generation of a frame per step.</p>

<p>The catch is equally straightforward. Predictive representation learning has a failure mode called collapse: the model can drive the prediction loss to zero by mapping every input to the same vector. Keeping representations informative without labels, and doing it stably at scale, is the problem that has kept JEPA out of frontier systems. It is also exactly the problem Sun claims to have solved.</p>

<h2>The two papers under the tweet</h2>

<p>Sun did not appear from nowhere. In July he posted INTACT, a method for turning a visual intent into an action without searching over candidate action sequences; the revision on December 3 reports planning time falling from 1.48 seconds to 4.8 milliseconds, roughly one three-hundredth of the search-based baseline. In November he posted SADL, which treats representation collapse as a supply-and-demand imbalance: the layers downstream demand rich features, the encoder supplies too few, and the loss penalises the shortfall directly.</p>

<p>SADL is the more relevant of the two. It adds no trainable parameters and does not change the architecture; after one epoch, the effective rank of the encoder — a rough measure of how many independent directions the representation uses — rises to 3.4 to 6.4 times the baseline, and prediction error falls to between one-twentieth and one-three-hundredth of it. Those are the kind of numbers that make other researchers test a claim instead of mocking it.</p>

<p>They are also small numbers. Both papers work on compact vision-action models and simulated benchmarks, not on a foundation model trained on trillions of tokens. The gap between “collapse can be suppressed at this scale” and “this replaces next-token prediction” is the whole argument.</p>

<h2>Two reproductions, both small</h2>

<p>The first rebuild is called open_solved_jepa, published by a GitHub user named vanwayplus from Sun's earlier visual-action work and specifications that circulated after the tweet. Its diagnostic is the most useful thing to come out of the week. In a frozen SigLIP text space, the sentences “open the white box” and “close the white box” have a cosine similarity of 0.925 to 0.985; more than 90% of the embedding's energy sits in the static noun “white box”. Align a static camera frame to that vector and the geometry of a multi-object scene collapses. In the authors' test, robot success on multi-object tasks drops to 6.7%.</p>

<p>Their fix is to align language not to the picture but to the change of state in latent space — “pick up the cup” maps to the displacement of an object from table to air, not to a photograph of a cup. The resulting model has 10.16 million inference parameters. On an H200 it plans a step in 1.62 milliseconds, 616 times a second, or 0.44 milliseconds with CUDA Graph. On LIBERO, a 40-task simulated manipulation suite, it reaches a 46.7% macro success rate against 17.5% for static-frame alignment. It reverses unseen antonym pairs — push versus pull, open versus close — 75% of the time, and follows speed adverbs it never saw in training, from 2.07 to 9.30 centimetres per second.</p>

<p>The second, Roll-JEPA, attacks the accumulation of error over long horizons by breaking a long prediction into chained short transitions. It uses 19.88 million parameters, trains for about two hours on a single RTX 5090, and reaches 96.70% on LIBERO — 1,934 successes out of 2,000 trials. That number needs a caveat the repository states plainly: the model receives a fixed task identifier and 50 demonstrations per task, not free-form language. Under those conditions it is comparable to OpenVLA at 76.5% and OpenVLA-OFT at 97.1%, not superior to a generalist.</p>

<p>Both systems are three orders of magnitude smaller than a frontier language model and both are evaluated on a simulated tabletop. A reproduction proves that a mechanism can be built from a description. It does not prove that the mechanism scales, and scaling is the only thing that has ever separated a clever architecture from a paradigm.</p>

<h2>Why robot builders should care anyway</h2>

<p>Robotics has a data problem that language does not. Text is abundant and free; demonstrations of a hand turning a valve are neither. Teleoperation produces thousands of hours at great cost, and every new gripper or factory layout invalidates part of the set. A model that learns dynamics from ordinary video would change the economics of the entire industry, which is why Chinese embodied-AI companies keep funding video-pretrained world models even when the benchmarks are unconvincing.</p>

<p>Latency matters just as much. A language model can afford to emit one token at a time; a controller cannot afford to generate a frame at a time. If a latent model can predict the consequence of an action in a millisecond, planning becomes a search inside a representation instead of a rollout in a renderer. That is the practical case for JEPA in a robot cell, and it does not depend on the grand claim about replacing LLMs.</p>

<p>The counter-case is the benchmark itself. LIBERO is a simulated kitchen with rigid objects and short tasks. Real assembly involves contact, friction, cables, cloth and recovery from failure, none of which a tabletop score captures. And JEPA still has no scaling law. Nobody can say whether ten times the compute buys ten times the capability, or another collapse dressed up as a result.</p>

<h2>The quieter route in the same month</h2>

<p>Four days before the tweet, a very different Chinese claim about the future of LLMs shipped actual weights. InfiX, founded by Yang Hongxia — formerly head of Alibaba DAMO's M6 team and of ByteDance's US large-model effort — released InfiX-V1, a 209-billion-parameter mixture-of-experts model with 14 billion active parameters, trained from scratch for about one million dollars of compute.</p>

<p>The method, called PACE, grows the network during pretraining instead of fixing its shape on day one: widen and deepen in four stages, upgrade the data difficulty in step, and cut cross-node communication while keeping experts balanced. The model consumed 13.36 trillion tokens, averaged 80.59 across 23 Chinese and English benchmarks, and reports an intelligence-per-compute score 8 times the best comparison. Its post-trained version scores 92.00 on SWE-bench Verified. The weights and, unusually, the training path are being opened.</p>

<p>The two stories are answers to the same anxiety, and they point in opposite directions. InfiX says the LLM is too expensive to train, so make training cheap. Sun says the LLM is the wrong objective, so predict states instead of tokens. One has artifacts today and a modest claim; the other has a spectacular claim and, so far, a video to come. Both are Chinese teams, and both are being read locally as evidence that the compute hierarchy can be escaped. Only one of those readings can be tested this month.</p>

<h2>What would count as proof</h2>

<p>Four things, in order. A technical report with held-out evaluations rather than selected demos. Code and weights that a lab outside Zhejiang can run without the author in the room. A scaling curve past a billion parameters that shows collapse staying suppressed as the model grows. And one contact-rich task on a real robot, because that is where every world model so far has met the physical world and lost.</p>

<p>Sun has promised the first two, in some form, within weeks. Until they exist, the fair summary is this: a student with two credible preprints, a claim far larger than his evidence, and a global audience that has already decided which story it prefers. The LLM will not be replaced by a tweet. It could, eventually, be replaced by a representation — which is why the next release matters more than the last post.</p>

<h2>Sources</h2>
<ul class="source-list">
  <li><a href="https://www.ithome.com/1/043/216.htm" target="_blank" rel="noopener">IT之家, The Zhejiang PhD's JEPA is not out yet, but two open-source reproductions exist, 17 December 2026</a> — the tweet, the view count, LeCun's reply, the two GitHub projects, open_solved_jepa and Roll-JEPA specifications and scores.</li>
  <li><a href="https://www.leiphone.com/category/ai/zQAjSeeo6gglippn.html" target="_blank" rel="noopener">雷峰网, 24 hours after “JEPA solved”: traffic or China's GPT moment?, 16 December 2026</a> — Sun's background, INTACT and SADL, Zhao Hao's response, the missing paper and code.</li>
  <li><a href="http://news.qq.com/rain/a/20261216A0CSC600?adChannelId=tech" target="_blank" rel="noopener">腾讯新闻, A Zhejiang PhD claims to have cracked JEPA, 16 December 2026</a> — LeCun's comment, the SADL effective-rank and error figures, INTACT planning latency, V-JEPA 2 parameters and pretraining data.</li>
  <li><a href="https://www.163.com/dy/article/LE9VS4S705118HA4.html" target="_blank" rel="noopener">网易 / AI科技评论, “Completely solved JEPA” after 24 hours, 16 December 2026</a> — the “too dangerous” remark, the promised video, the planned paper title, Zhao Hao's WeChat post.</li>
  <li><a href="https://github.com/vanwayplus/open_solved_jepa" target="_blank" rel="noopener">GitHub, open_solved_jepa</a> — the SigLIP cosine measurements, state-change alignment, LIBERO results and latency.</li>
  <li><a href="https://github.com/teee000/Roll-JEPA" target="_blank" rel="noopener">GitHub, Roll-JEPA</a> — temporal factorization, parameter counts, training time and LIBERO results, including the fixed-task-ID caveat.</li>
  <li><a href="https://infix.io/news/infix-v1-launch" target="_blank" rel="noopener">InfiX, From tens of millions to one million: InfiX-V1 redefines frontier model training, 1 December 2026</a> — PACE, 209B/14B, training cost, benchmark averages and IPC.</li>
  <li><a href="https://jigou.jiqizhixin.com/articles/2026-12-01-7" target="_blank" rel="noopener">机器之心, The former Alibaba and ByteDance core team trains a frontier model for $1 million, 1 December 2026</a> — 13.36 trillion tokens, the 30% training-cost comparison, SWE-bench Verified 92.00, Yang Hongxia's history.</li>
</ul>

<h2>Related analysis</h2>
<ul class="source-list">
  <li><a href="china-robotics-week-dec-11-15.html">A car brand, a bionic face and a sub-second brain: China's robot week</a> — the five days that moved the industry from demos to delivery.</li>
  <li><a href="luxshare-openai-ai-hardware.html">OpenAI's first device is a donut, not a robot — and Luxshare is building it</a> — where the hardware supply chain actually stands.</li>
  <li><a href="lingyi-meta-humanoid-odm.html">Meta's robot body is being sourced in Dongguan — the order is not signed yet</a> — the other American AI giant shopping in the Pearl River Delta.</li>
</ul>
"""