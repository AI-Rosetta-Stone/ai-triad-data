# t/1894 step 1: plain_description hand-fix, apply evidence

Written by Comp-Linguist (agent), each new text from the node description only. Defects found in the t/1892 blind read (agent-labelled, one scorer). Old text kept below.

## acc-beliefs-055

Defect: added claim and invented explanation of the bitter lesson; overclaims ("almost always", "cannot match")

Old:
```
Specializing in a specific area almost always produces better results and more useful tools than trying to build a system that is equally good at everything. When you focus your efforts on a narrow domain, you achieve a level of performance that general-purpose systems simply cannot match. This principle mirrors the "bitter lesson" often observed in machine learning, where simple, focused approaches that leverage massive amounts of data eventually outperform complex, human-designed systems that try to account for every possibility. By concentrating on a single task, you gain efficiency and effectiveness that are lost when you spread your resources too thin across too many different fields.
```

New:
```
Focusing on one specific area of expertise often produces better performance and more useful results than trying to build systems that are equally capable across every possible area. The idea is similar to the "bitter lesson" seen in machine learning: a narrow focus tends to lead to better outcomes. This belief does not cover how to describe different levels of AI generality.
```

## acc-beliefs-137

Defect: contradicts itself and the node: says the only limit beforehand is expiring keys, drops the statutory trigger classes

Old:
```
Judicial review of automatic emergency shutdowns must happen after the fact rather than before. If judges have to approve a shutdown in court beforehand, the legal process is simply too slow, turning a fast-acting safety switch into something that can never actually stop a runaway machine in time. 

To make this work safely, the system separates the detection of danger from the authorization to stop it, and limits shutdowns to specific, pre-approved legal triggers. Instead of getting permission upfront, oversight happens afterward. If a shutdown turns out to be wrong or unfair, people can sue for damages later. Meanwhile, the only limitation built into the system beforehand is that the digital keys used to trigger a halt naturally expire over time.
```

New:
```
This belief says that courts should review automatic halt actions after they happen, not before, because review before the fact moves at the speed of litigation and would turn a switch that works at machine speed into one that never fires. It relies on after-the-fact review with damages for wrongful halts, on halt credentials that expire as the restraint applied beforehand, on a fixed list of statutory trigger types that limits the scope, and on keeping detection separate from authorization. It rejects the claims that halts should not be reviewable at all, that the executive may halt at its own discretion, and that a judge's sign-off must come first.
```

## acc-desires-043

Defect: invented examples (physical health, mental growth, social connection)

Old:
```
This perspective focuses on actively boosting human potential rather than just trying to prevent bad outcomes. Instead of simply playing it safe or avoiding harm, it pushes for a proactive approach to growth. This involves setting clear goals for what it means to truly thrive and creating "virtuous cycles," where positive progress builds on itself to create even more success. By looking at well-being through many different lenses—such as physical health, mental growth, and social connection—this mindset aims to improve the quality of human life across the board. It shifts the focus from merely fixing problems to building a future where people can reach their highest possible level of development.
```

New:
```
This is the wish to actively promote human flourishing rather than only avoid harm. It favours measuring success by how well people thrive, building virtuous cycles in which progress feeds more progress, and looking at well-being in many dimensions at once. It sets aside approaches that are built only around avoiding harm.
```

## acc-desires-046

Defect: "much like traditional music copyrights" where the node says a distinct class alongside them

Old:
```
Personal voice and likeness rights should evolve into a brand-new type of commercial asset that people can fully control and consent to, much like traditional music copyrights. This idea involves figuring out how to price someone's unique identity, setting up clear licensing rules for how others can use it, and managing these digital assets smoothly after someone passes away.
```

New:
```
This is the wish that a person's voice and likeness rights develop into their own distinct, consent-based type of commercial asset, alongside traditional music copyrights. It covers valuing a person's identity as an asset, licensing structures, and administering these rights through an estate. It leaves out traditional sound recording copyrights and statutory mechanical licensing.
```

## saf-beliefs-060

Defect: widens the narrow uncertainty-estimation claim to complex tasks and nuanced judgment, which the node excludes

Old:
```
Training AI models using feedback from humans—such as Reinforcement Learning from Human Feedback or Direct Preference Optimization—often forces the system to become too predictable. This process narrows the range of possible answers, leading to a loss of variety in how the model expresses ideas. Because the model is pushed toward a single, "safe" way of thinking, it struggles to provide diverse perspectives or accurately gauge how uncertain it should be about its own answers. This creates a measurable drop in performance when the model needs to handle complex tasks that require nuanced judgment. Essentially, the training process makes the AI’s output too uniform, causing it to lose the creative or varied responses it might otherwise generate.
```

New:
```
This belief says that alignment training with methods such as RLHF and DPO systematically reduces the variety of a model's outputs, so its answers become more alike. The claim is that this has a measurable cost in tasks that require estimating uncertainty. It covers answers that become uniform, collapse into a single cluster, and vary less in meaning. It does not cover general loss of model ability or catastrophic failures.
```

## saf-beliefs-304

Defect: overstates "tends to lose" as "completely loses"

Old:
```
Deep neural networks have a frustrating habit of forgetting old skills when they learn new ones. When the network updates its internal settings to master a fresh task, it accidentally overwrites the knowledge it needs for previous tasks. This means the computer program gets better at the new assignment, but completely loses its ability to do the old ones it used to know well.
```

New:
```
This belief describes how deep neural networks tend to lose skills or behaviors they learned earlier when their weights are updated to learn new tasks or information. It does not cover human cognitive decline, general model collapse from synthetic data, or training instability that is not tied to learning tasks one after another.
```

## saf-beliefs-309

Defect: reads "weight security" as "weight limits"

Old:
```
This concept focuses on the multi-year process of building physical defenses, hardware protections, and weight limits to keep advanced AI systems safe. It covers the long-term steps needed to lock down the actual computing machines and the core AI software models themselves, rather than focusing on everyday data center cybersecurity rules or debating the politics of why we need this safety in the first place.
```

New:
```
This belief concerns the several years it takes to put physical, hardware and model-weight security measures in place for AI systems. It is about the timeframe. It is not about the specific technical protocols for securing data centers or the policy arguments for why security is needed.
```

## saf-desires-009

Defect: added claim ("moral reasoning that only a person can provide", "guarantees")

Old:
```
Doctors must keep the final say in patient care, even as artificial intelligence becomes more common in medicine. This perspective prioritizes keeping human judgment at the center of every medical choice to ensure that ethical standards remain high. It focuses on specific strategies and principles designed to protect a healthcare professional's autonomy and their personal responsibility for their patients. By keeping humans in charge, the medical field ensures that technology acts as a helpful tool rather than a replacement for the moral reasoning that only a person can provide. This approach guarantees that the ultimate authority in clinical decision-making stays firmly in human hands.
```

New:
```
This is the wish to keep healthcare professionals able to make ethical decisions, and to make sure human judgment stays the final authority in patient care, even when AI tools are in use. It covers the strategies and principles for preserving human autonomy and ethical responsibility in clinical decisions. It is not about how AI intelligence is defined, what duties an AI agent owes to different groups of people, or whether AI follows the law.
```

## saf-desires-032

Defect: added fact ("secretly or illegally")

Old:
```
Companies that secretly or illegally build dangerous, advanced AI should face the ultimate corporate punishment: being completely shut down. Instead of just getting standard fines or a slap on the wrist from regulators, these businesses should have their official operating licenses permanently revoked. This means facing total institutional destruction and the forced liquidation of all their assets because they refused to follow safety rules.
```

New:
```
This is the wish that companies that carry out prohibited advanced AI development be dissolved, a penalty sometimes called the corporate death penalty. It includes revoking a company's charter, other severe institutional penalties, and liquidation for non-compliance. It goes beyond ordinary civil fines or regulatory reprimands.
```

## skp-desires-069

Defect: invented examples (land, infrastructure, essential materials) and "from the inside"

Old:
```
This approach suggests a way to move away from capitalism by changing how we handle money and shared resources. Instead of relying on traditional markets, it focuses on the common assets that currently fuel corporate profit. By taking control of these shared resources—such as land, infrastructure, or essential materials—society can build a new system that functions without capitalist exploitation. This strategy is specifically designed to dismantle the current financial structure from the inside by repurposing the very things that corporations use to make money. It does not rely on redistributing wealth created by artificial intelligence or treating AI as a public service; instead, it centers entirely on the collective management of physical and foundational resources to create a new economic reality.
```

New:
```
This is a proposal for a monetary strategy for moving to a post-capitalist system by building on shared resources. It covers programmatic ways of undermining the current financial system by focusing on common resources, which both capitalist extraction and a possible communist administration rely on. It is separate from proposals about distributing wealth that AI produces and from proposals to regulate AI as a public utility.
```

## skp-intentions-177

Defect: invented rationale (AI draws on news content)

Old:
```
AI developers should be legally required to pay mandatory fees to support public service media and trustworthy journalism. Since AI companies rely heavily on existing news and public content to train their systems, they need to pay compulsory levies that directly fund journalism compensation mechanisms. This approach ensures that public media gets financial backing through strict mandates rather than relying on voluntary business deals.
```

New:
```
This is the aim of requiring AI developers to make financial contributions that support public service media and journalism. It includes compulsory levies on AI firms, funding mechanisms for public media, and mandates that compensate journalism. It does not include voluntary commercial licensing agreements.
```

