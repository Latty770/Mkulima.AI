# Geo.ai
AI-Powered Soil Health Scorecard for Regenerative Agriculture in Kenya.
## The Problem: Slow, Expensive Soil Diagnosis

Live Demo: https://geo-ai-yoyu.onrender.com
Pitch Deck: https://www.canva.com/design/DAG1opzGoYc/RTNF_H9aKhnRZFKVxr-zbA/edit?utm_content=DAG1opzGoYc&utm_campaign=designshare&utm_medium=link2&utm_source=sharebutton

In Kenya, as in much of East Africa, the foundation of regenerative agriculture and reforestation efforts is **soil health**. However, traditional soil testing methods are:
1.  **Cost-Prohibitive:** Expensive lab fees are inaccessible to smallholder farmers and community-led restoration groups.
2.  **Time-Consuming:** Weeks-long turnaround times prevent timely intervention and decision-making during critical planting seasons.

This bottleneck slows down land restoration, exacerbates degradation, and limits climate resilience efforts.

##  The Geo.ai Solution: Instant, Localized Intelligence

**Geo.ai** is a rapid, scalable, AI-driven advisory tool designed to democratize access to critical agricultural intelligence. We eliminate the lag and cost of traditional testing by providing:

1.  **Instant Soil Health Scoring:** Simulates the ingestion of remote sensing data (like NDVI) to generate an immediate **Soil Health Score (0-100)** for any given parcel of land.
2.  **Hyper-Local AI Advice:** Using **Gemini**, the application generates three specific, actionable regenerative agriculture steps. This advice is **localized** to the farmer's **Kenyan County**, recommending indigenous crops (like *Tithonia* or *Grevillea*) and context-appropriate techniques (like Zai pits for ASAL regions).

##  Technical Innovation & Architecture

The core innovation lies in the tight integration of simulated geospatial data with advanced Generative AI:

$$
\text{Raw Land Parameters} \xrightarrow{\text{Scoring Logic}} \text{Soil Health Score} \xrightarrow[\text{Prompt Engineering}]{\text{Gemini API}} \text{Actionable, Localized Advice}
$$

| Component | Role in Project | Impact |
| :--- | :--- | :--- |
| **Simulated NDVI/GIS Data** | Provides the quantitative input (the "diagnosis"). | Validates the concept of using low-cost satellite data as a proxy for expensive lab work. |
| **Flask + Python Backend** | Facilitates the lightweight, client-ready web interface (our MVP). | Demonstrates the feasibility of deployment and end-user accessibility on a mobile device or simple browser. |
| **Gemini AI Core** | The engine that translates a generic score into **hyper-localized, actionable wisdom**. | Converts a raw number into genuine, practical farming knowledge, closing the gap between data and direct impact. |

##  Scalability and Future Impact

Geo.ai is built as a proof-of-concept that is ready to scale:

* **Integration Ready:** The simulated data logic is designed to be swapped out easily with direct API calls to actual GIS providers (e.g., Google Earth Engine, Sentinel Hub).
* **Mass Adoption:** By focusing on simplicity and mobile accessibility, Geo.ai can be distributed rapidly to community health workers and agricultural extension officers across Kenya, massively accelerating the adoption of sustainable farming and reforestation techniques.

**Geo.ai: Coding for the Planet, one soil score at a time.**