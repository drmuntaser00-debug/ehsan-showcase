# Ehsan (الإحسان)

**A dialect-first Arabic AI agent platform. Telegram-first. Starting with Sudanese Arabic, because almost nobody serves it.**

> The Ehsan platform is built on a fork of the open-source [ZeroClaw](https://github.com/zeroclaw-labs/zeroclaw) agent runtime (v0.9.0, MIT OR Apache-2.0). It is **not** the official ZeroClaw and is not affiliated with ZeroClaw Labs. See [Attribution and license](#attribution-and-license).

## مقدمة بالعربية

الإحسان مشروع وكيل ذكاء اصطناعي عربي يفهم اللهجات العربية كلها ويرد بها. بدأنا باللهجة السودانية لأنها غير مخدومة تقريبا في أدوات الذكاء الاصطناعي. الوكيل مساعد عام، وله موظفون متخصصون لأصحاب المتاجر (مبيعات، دعم، مخزون)، ويعمل أولا على تيليجرام. نبني بيانات التدريب من مصادر مرخصة وبموافقة أصحابها فقط، ولا ننسخ نصوصا محمية ولا نجمع بيانات بالكشط.

## What Ehsan is

- **Dialect-first.** The goal is Arabic in the way people actually speak it, across dialects, not only Modern Standard Arabic. Sudanese is the first dialect we are building for. Egyptian, Gulf and others follow, each with its own country profile (currency, units, vocabulary).
- **General assistant plus store employees.** One assistant for everyday questions, and employee agents that work for a shop owner: answer customers from the store's own product data, take orders, escalate to a person.
- **Telegram first.** Customers talk to a store bot. The owner manages products, offers and reports from Telegram commands and a Telegram Mini App.
- **Honest by design.** A store agent sells only from store data. If a fact is not in the data it says so. It does not invent product claims, prices or stock, and it refuses pressure tricks (fake discount codes, "the manager said half price").

Target markets, in order: Sudan, Egypt, then the Gulf.

## The whole project, and what the grant would fund

Ehsan is a platform, and the dialect model is one part of it. We want reviewers to see both.

**The platform (built on the ZeroClaw runtime):**
- A general Arabic assistant that talks to people on Telegram first. Other channels are planned, not built.
- Store employee agents for shop owners: they answer customers from the store's own data, handle orders and hand hard cases to a person. Each store gets its own bot, with separate data per store.
- An owner side: product import, offers, reports and a Telegram Mini App.
- A test and scoring setup (192 store cases) so every new version gets a pass/fail number instead of a feeling.
- All of this runs today on a development service with synthetic data. It has not launched to customers.

**The funded focus: the dialect model.** Today the platform calls general-purpose models through APIs, and they do not speak Sudanese Arabic well. The compute we are asking for would go to one thing: fine-tuning a small open model (Qwen3-1.7B, QLoRA) on licensed and consented Sudanese data, evaluating it, and publishing the results. The platform is where that model would be used and tested. The compute would not pay for platform running costs.

## Status (read this first)

This is an early, actively developed project run by a single founder. We prefer to say plainly what is and is not done.

| Area | State |
|---|---|
| Runtime and Telegram store bot | Running on a development service. Not yet launched to customers. |
| Store data tools (catalog, stock, offers, units, orders) | Built and tested on the development bot. |
| Owner Mini App (products, images, offers, settings) | Built, in development. |
| Evaluation set for the store agent | 205 cases, with a scorer. See [`evaluation/`](evaluation). |
| Sudanese dialect corpus | In progress, collected by consented contribution (see below). |
| Fine-tuning on Qwen | **Planned.** Not trained yet. A small QLoRA smoke test is waiting for GPU time. |
| Voice | Experimental text-to-speech for store replies. Voice input is not enabled. |

## Data stance: licensed and consented only

We do not scrape. Training data for Ehsan must pass a license gate before it is used:

- **Contributed dialect data** comes from people who opt in through a Telegram contribution bot, with consent recorded, and goes through review before it counts.
- **Original question-answer pairs.** We write our own Sudanese store Q&A pairs (a first set of 50 is in draft) instead of copying text. Each pair is reviewed by a native speaker before it is marked as confirmed.
- **Reference works** such as dictionaries are used only to check the meaning of a word. No sentences are copied, trained on or published from them.
- **Open sources** are used only when their license allows it, and are listed with license and use in [`SOURCES.md`](SOURCES.md).
- **Recordings** of real speakers are collected only with the speaker's consent and used only for the purpose they agreed to. Each recording carries its consent status, and anything without it stays out of training.
- Our policy is that customer conversations are not used for training. No real customer data or secrets are in this repository (test data is synthetic).

## Model plan

- Base model: **Qwen** (chosen). Qwen3 family, Apache-2.0 on the Hugging Face model cards.
- Model size: **Qwen3-1.7B**, small enough to be cheap to run.
- Method: **QLoRA** fine-tuning with PyTorch and Unsloth on the licensed, reviewed dialect data, then evaluation against our own test set before anything is used in production.
- Compute need: a single mid-range GPU (A10 or T4 class, 16 to 24 GB VRAM) for a few hours per run.
- Before any training we compare candidates on our own store test set (66 comparable cases so far). Both models we tried fail dialect matching, which is the gap this project targets.

## Openness

The plan is to publish the training code, the results and a short evaluation write-up on GitHub, so reviewers and the community can read and check our work. This research part is published under the MIT license below. The Ehsan platform is a separate closed product and is not released here. Data that cannot be redistributed (for example consented recordings) stays private, and we say so where it applies.

## What is in this repository

This repository is the public showcase of the project. The agent runtime and the store layer live in a private working repository for now. Here you will find:

| Path | What is in it |
|---|---|
| `README.md` | This overview |
| `evaluation/` | The store-agent evaluation set (205 cases, synthetic shops and data only), the scoring script (`score.py`, run `python3 score.py --selftest` to check the scorer) and a blank answer sheet |
| `SOURCES.md` | Open-source projects whose ideas we adapted, with their licenses and how we used them |

Training code, results and an evaluation write-up will be added here as they are produced.

## Attribution and license

The Ehsan platform is built on [ZeroClaw](https://github.com/zeroclaw-labs/zeroclaw) by ZeroClaw Labs, which is dual-licensed **MIT OR Apache-2.0**. Our separate, private platform repository keeps the upstream license files and NOTICE unchanged. This showcase repository does not contain ZeroClaw code. Third-party sources we adapted ideas from are credited in [`SOURCES.md`](SOURCES.md).

The only official ZeroClaw repository is `zeroclaw-labs/zeroclaw`. This repository is a separate project and contains no ZeroClaw code.

**License of this repository: MIT** (see [`LICENSE`](LICENSE)). It covers the research part of Ehsan that lives here: the evaluation set, the scoring script, and the training code and results for the Sudanese dialect model as we publish them. Third-party material mentioned in `SOURCES.md` stays under its own license, and datasets keep their own licenses and are not relicensed by this repository.

**The Ehsan platform itself** (the agent runtime, the store employees and the product around them) is a separate, closed commercial product. It is not in this repository.

## Contact

Project owner: Muntaser Mohamed ([@drmuntaser00-debug](https://github.com/drmuntaser00-debug) on GitHub).
