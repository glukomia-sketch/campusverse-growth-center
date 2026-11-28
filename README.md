# CampusVerse Growth Center

**An AI-assisted attendee growth, campaign management, and decision-support platform for CampusVerse 2027**

**Project Category:** Product Management | Growth Strategy | Analytics | AI-assisted Decision Support

---

## 1. Project Overview

CampusVerse Growth Center is a Streamlit-based growth management prototype designed for CampusVerse 2027, a proposed two-day inter-college cultural festival in Hyderabad.

The platform helps the festival growth team monitor attendee acquisition, evaluate marketing campaign performance, manage execution tasks, and identify data-driven growth opportunities.

It brings historical event analytics, campaign management, execution tracking, and an AI-assisted growth analyst into one centralized workspace.

The objective is to demonstrate how product thinking, growth analytics, and AI-assisted decision support can help an event team make more informed attendee growth decisions.

## 2. Problem Statement

Growing attendance for a multi-college cultural festival requires coordinating several acquisition channels, converting interested students into registrations, improving physical attendance, and managing campaign execution.

Without a centralized growth management system, teams may struggle to:

- Identify which acquisition channels deliver verified attendees efficiently.
- Monitor the conversion funnel from identified prospects to physical attendees.
- Track campaign budgets and performance.
- Coordinate growth initiatives across colleges and acquisition channels.
- Identify attendance conversion bottlenecks.
- Translate performance data into measurable actions.

CampusVerse Growth Center addresses these challenges through a unified analytics and execution platform.

## 3. Key Product Features

### 3.1 Growth Dashboard

- Displays key attendee growth metrics.
- Tracks the acquisition and attendance funnel.
- Compares performance against base and stretch planning targets.
- Monitors marketing expenditure and budget utilisation.
- Provides visibility into attendance progress.

### 3.2 Campaign Manager

- Create, update, and manage marketing campaigns.
- Track campaign budgets and attendee targets.
- Record registrations and verified attendees.
- Evaluate attendance conversion and cost per verified attendee.
- Compare acquisition channel performance.

### 3.3 Execution Tracker

- Create and manage growth-related tasks.
- Assign task owners and priorities.
- Track task status and due dates.
- Prevent duplicate task creation based on task names.
- Convert approved AI recommendations into execution tasks.

### 3.4 AI Growth Analyst

- Answers questions about historical growth metrics and campaign performance.
- Identifies potential growth opportunities and bottlenecks.
- Suggests measurable experiments and actions.
- Distinguishes observations from hypotheses.
- Generates proposed execution tasks.
- Requires human approval before creating proposed tasks in the Execution Tracker.
- Retains chat history using SQLite.

## 4. Growth Objective and North Star Metric

**North Star Metric: Unique verified physical attendees.**

The primary objective is to increase the number of unique students who physically attend CampusVerse 2027.

A student attending both festival days should be counted only once in the North Star Metric.

### Proposed Growth Targets

| Scenario | Unique Verified Attendee Target |
|---|---:|
| Historical baseline (CampusFest 2025) | 2,050 |
| Base target (CampusVerse 2027) | 2,500 |
| Stretch target (CampusVerse 2027) | 3,200 |
| Assumed planning capacity | 3,500 |

The base target represents approximately 21.95% growth over the historical baseline, while the stretch target represents approximately 56.10% growth.

The assumed capacity is a planning constraint and must be validated against the selected venue and event operations.

## 5. Historical Dataset and Baseline Analysis

### 5.1 Primary Dataset

The project uses the CampusFest 2025 historical case dataset supplied as part of the RISA assignment.

The workbook contains information relating to event details, targets, campaigns, marketing activity, people, engagement, registrations, registration history, and check-ins.

It is used to demonstrate attendee funnel analysis, campaign evaluation, and growth planning.

### 5.2 Historical Performance

| Metric | Historical Value |
|---|---:|
| Identified People | 3,625 |
| Registrations | 2,800 |
| Confirmed Registrations | 2,500 |
| Cancelled Registrations | 183 |
| Waitlisted Registrations | 88 |
| Interested Registrations | 29 |
| Registered Verified Attendees | 1,925 |
| Walk-ins | 125 |
| Total Verified Attendees | 2,050 |
| Attendance Goal | 2,200 |
| Marketing Spend | ₹2,74,000 |
| Marketing Budget | ₹3,00,000 |

Total verified attendees are calculated as:

1,925 registered verified attendees + 125 walk-ins = **2,050 verified attendees**.

The historical attendance result was 150 below the supplied attendance goal of 2,200.

These are case-dataset figures, not independently verified market-wide research or actual CampusVerse 2027 outcomes.

### 5.3 Historical Growth Metrics

| Metric | Calculation | Result |
|---|---|---:|
| Prospect-to-registration conversion | 2,800 / 3,625 | 77.24% |
| Registered attendee show-up rate | 1,925 / 2,800 | 68.75% |
| Overall verified attendance conversion | 2,050 / 3,625 | 56.55% |
| Marketing budget utilisation | ₹2,74,000 / ₹3,00,000 | 91.33% |
| Channel-attributed cost per verified attendee | ₹2,74,000 / 1,925 | ₹142.34 |

**Metric definitions:**

- Prospect-to-registration conversion measures registrations relative to identified people.
- Registered attendee show-up rate measures registered verified attendees relative to registrations. It excludes walk-ins.
- Overall verified attendance conversion includes registered verified attendees and walk-ins.
- Channel-attributed cost per verified attendee uses 1,925 channel-attributed verified attendees. The 125 walk-ins are not included in this channel-level denominator because they are unattributed.

Historical attribution supports channel comparison but does not establish causal or incremental impact.

## 6. Research and Data Sources

The growth strategy uses evaluator-provided historical data, secondary research, and explicitly stated planning assumptions.

### 6.1 Primary Data Source

**CampusFest 2025 historical case dataset**

- Supplied as part of the RISA assignment.
- Used to analyse attendee funnel performance, registrations, verified attendance, marketing expenditure, and acquisition channels.
- Used as the quantitative baseline for growth planning.
- Not treated as independently verified market-wide event data.

### 6.2 Secondary Research

The following sources were considered to understand the Hyderabad higher-education ecosystem:

- **Times of India:** Reporting on Hyderabad's college ecosystem and its relative position among Indian cities. Used as directional context rather than a current institution count.
- **Shiksha – Hyderabad Colleges Directory:** Used to explore the variety of educational institutions and potential college segments. Directory listings may contain duplicates or different institution types.
- **AISHE 2021–22 – All India Survey on Higher Education:** Used for broader Telangana higher-education context. Statewide enrolment figures are not a direct estimate of Hyderabad's addressable student market.

### 6.3 Research Limitations

- No independently validated estimate of Hyderabad's total addressable student population was established.
- College directories are discovery sources, not verified unique-college counts.
- Telangana-wide enrolment cannot be directly treated as Hyderabad-specific market size.
- Historical event performance may not directly predict CampusVerse 2027 outcomes.
- Therefore, the growth strategy uses capacity-led scenario planning instead of unsupported TAM estimates.

## 7. Planning Assumptions and Target Calculations

| Assumption | Planning Value | Rationale |
|---|---:|---|
| Event duration | 2 days | Proposed festival format |
| Attendance format | Competitions and general attendance | Supports multiple participation segments |
| Base attendance target | 2,500 | Primary growth objective |
| Stretch attendance target | 3,200 | Higher-growth scenario |
| Assumed venue capacity | 3,500 | Planning constraint, subject to validation |
| Historical verified attendance | 2,050 | Supplied case dataset |
| Historical marketing spend | ₹2,74,000 | Supplied case dataset |

### 7.1 Base Growth Scenario

Additional attendees required:

2,500 − 2,050 = **450 additional verified attendees**

Required growth rate:

(450 / 2,050) × 100 = **21.95%**

Capacity utilisation:

(2,500 / 3,500) × 100 = **71.43%**

### 7.2 Stretch Growth Scenario

Additional attendees required:

3,200 − 2,050 = **1,150 additional verified attendees**

Required growth rate:

(1,150 / 2,050) × 100 = **56.10%**

Capacity utilisation:

(3,200 / 3,500) × 100 = **91.43%**

These are planning scenarios, not guaranteed outcomes. Venue capacity, operational constraints, and acquisition performance must be validated before execution.

## 8. Detailed Growth Funnel and Calculations

### 8.1 Historical Attendee Funnel

| Funnel Stage | Historical Count |
|---|---:|
| Identified People | 3,625 |
| Registrations | 2,800 |
| Registered Verified Attendees | 1,925 |
| Walk-ins | 125 |
| Total Verified Attendees | 2,050 |

### 8.2 Registration Requirements for CampusVerse 2027

The historical registered attendee show-up rate of 68.75% is used as an initial planning assumption.

**Base scenario: 2,500 verified attendees**

Required registrations:

2,500 / 0.6875 = 3,636.36

Rounding up to the next whole registration:

**Approximately 3,637 registrations**

**Stretch scenario: 3,200 verified attendees**

Required registrations:

3,200 / 0.6875 = 4,654.55

Rounding up:

**Approximately 4,655 registrations**

These estimates exclude walk-ins to avoid relying on an uncertain acquisition source.

### 8.3 Estimated Prospect Requirements

Using the historical prospect-to-registration conversion rate of 77.24%:

**Base scenario**

Required prospects:

3,637 / 0.7724 = 4,708.7

**Approximately 4,709 identified prospects**

**Stretch scenario**

Required prospects:

4,655 / 0.7724 = 6,027.4

**Approximately 6,028 identified prospects**

### 8.4 Growth Planning Implications

- The base scenario requires approximately 450 more unique verified attendees than the historical baseline.
- The stretch scenario requires approximately 1,150 additional unique verified attendees.
- Improving registration-to-attendance conversion can reduce the number of registrations required.
- Registrations and verified attendance must be monitored separately.
- Unique attendees must be deduplicated across both festival days.
- Walk-ins should be tracked separately from channel-attributed registrations.

These estimates use historical conversion rates as planning assumptions. Actual performance may change with audience mix, event programming, campaign execution, and operational factors.

## 9. Historical Acquisition Channel Analysis

Historical channel performance provides a starting point for allocating acquisition effort.

| Channel | Spend | Registrations | Verified Attendees | Attendance Conversion | Cost per Verified Attendee |
|---|---:|---:|---:|---:|---:|
| Campus Ambassadors | ₹42,000 | 520 | 390 | 75.00% | ₹107.69 |
| Paid Social | ₹93,000 | 680 | 340 | 50.00% | ₹273.53 |
| Creator Partners | ₹59,000 | 350 | 175 | 50.00% | ₹337.14 |
| College Partnerships | ₹31,000 | 450 | 385 | 85.56% | ₹80.52 |
| Student Referrals | ₹19,000 | 350 | 275 | 78.57% | ₹69.09 |
| Organic Search | ₹14,000 | 250 | 195 | 78.00% | ₹71.79 |
| Community Groups | ₹16,000 | 200 | 165 | 82.50% | ₹96.97 |
| **Total** | **₹2,74,000** | **2,800** | **1,925** | — | **₹142.34 overall** |

### 9.1 Key Observations

**College Partnerships**

- Highest historical attendance conversion among the listed channels at 85.56%.
- Delivered 385 verified attendees at ₹80.52 per verified attendee.
- Indicates an opportunity to test structured college-level partnerships.

**Student Referrals**

- Lowest historical cost per verified attendee at ₹69.09.
- Delivered 275 verified attendees.
- Suggests that peer-to-peer acquisition deserves further testing.

**Campus Ambassadors**

- Delivered the highest historical verified attendee volume at 390.
- Cost per verified attendee was ₹107.69.
- Provides a potentially scalable acquisition mechanism through campus-level representatives.

**Paid Social and Creator Partners**

- Had higher historical acquisition costs and lower attendance conversion.
- May still support awareness and discovery, but their incremental contribution needs to be validated before larger investments.

**Combined Partnerships and Referrals**

- Delivered 660 of 1,925 channel-attributed verified attendees, approximately 34.29%.
- Accounted for ₹50,000 of the ₹2,74,000 historical spend, approximately 18.25%.

These comparisons are directional. Historical attribution does not prove that a channel independently caused the observed attendance.

## 10. Growth Strategy and Prioritization Framework

### 10.1 Proposed Growth Strategy

The CampusVerse 2027 growth strategy focuses on five acquisition initiatives:

1. College partnerships.
2. Campus ambassadors.
3. Student referral programmes.
4. Competition-led acquisition.
5. Digital campaigns and creator partnerships.

The strategy combines channels with stronger historical efficiency and new acquisition hypotheses that require controlled pilots.

### 10.2 Prioritization Framework

A qualitative **Impact–Effort and Evidence Confidence** framework is used to prioritize initiatives.

Each initiative is assessed on:

- **Potential impact:** Ability to contribute unique verified attendees.
- **Execution effort:** Budget, coordination, and operational complexity.
- **Evidence confidence:** Strength of historical performance evidence.
- **Scalability:** Potential to expand across colleges and student segments.

This is a qualitative prioritization framework, not a statistically validated RICE score.

| Initiative | Historical Evidence / Rationale | Priority |
|---|---|---|
| College Partnerships | Strongest historical attendance conversion at 85.56% | High |
| Student Referrals | Lowest historical cost per verified attendee at ₹69.09 | High |
| Campus Ambassadors | Highest historical verified attendee volume at 390 | High |
| Competition-led Acquisition | New participation-led acquisition hypothesis; requires pilot validation | Medium |
| Digital and Creator Campaigns | Higher historical acquisition costs; use targeted experiments | Medium |

### 10.3 Base Growth Allocation

The following is a proposed allocation of the 450 additional verified attendees required for the base scenario.

| Initiative | Incremental Attendee Target | Estimated Budget |
|---|---:|---:|
| College Partnerships | 130 | ₹10,468 |
| Campus Ambassadors | 100 | ₹10,769 |
| Student Referrals | 90 | ₹6,218 |
| Competition-led Acquisition | 80 | ₹15,000 |
| Digital and Creator Campaigns | 50 | ₹14,758 |
| **Total** | **450** | **₹57,213** |

The allocation is a planning proposal, not a guaranteed forecast. Historical channel costs are used as directional inputs where applicable; pilot budgets for newer initiatives are estimates.

The proposed acquisition budget is separate from venue, production, operations, prize, and event-delivery costs.

### 10.4 Proposed Experiments

| Initiative | Experiment | Success Measure |
|---|---|---|
| College Partnerships | Compare activated partner colleges with a matched non-partner group | Incremental verified attendees per college |
| Campus Ambassadors | Pilot ambassador programmes across selected colleges | Verified attendees and cost per verified attendee |
| Student Referrals | Test referral incentives against a non-incentivised group | Referral conversion and incremental attendance |
| Competition-led Acquisition | Pilot team and individual competitions | Qualified competition registrations and physical attendance |
| Digital and Creators | Test audience segments and creative variations | Cost per qualified registration and verified attendee |

Where feasible, experiments should use holdout or comparison groups to separate incremental impact from existing demand.

### 10.5 Proposed Management Thresholds

The following are proposed internal operating thresholds, not external industry benchmarks:

| Metric | Proposed Threshold |
|---|---:|
| College activation rate | At least 70% |
| Registered attendee show-up rate | At least 75% |
| Referral conversion | At least 20% |
| Cost per verified attendee | At most ₹120 |
| Competition registrations by T−4 weeks | At least 80% of target |

These thresholds should be reviewed as pilot data becomes available. Decisions should account for sample size, channel overlap, and operational constraints.

## 11. Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| Frontend and Application Framework | Streamlit |
| Data Processing | Pandas |
| Excel Integration | OpenPyXL |
| Database | SQLite |
| AI Integration | Google Gemini API |
| Visualization | Plotly |
| Environment Configuration | python-dotenv |
| Environment Management | Python Virtual Environment |

## 12. Project Structure

```text
CampusVerse-Growth-Center/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
├── test_gemini.py
│
├── data/
│   └── raw/
│       └── Attendee Dataset.xlsx
│
├── src/
│   ├── data_loader.py
│   ├── database.py
│   └── metrics.py
│
└── pages/
    ├── 1_Growth_Dashboard.py
    ├── 2_Campaign_Manager.py
    ├── 3_Execution_Tracker.py
    └── 4_AI_Growth_Analyst.py
```

**Local files excluded from version control:**

- `.env` — contains the Gemini API key.
- `.venv/` — local Python virtual environment.
- `data/growth_center.db` — local SQLite database and application records.
- Python cache files and local editor configuration.

The evaluator-provided workbook is included only because its publication has been confirmed as permitted for this submission.

## 13. Installation and Setup

### 13.1 Prerequisites

- Python 3.10 or later.
- A Google Gemini API key for AI functionality.
- The supplied attendee dataset.

### 13.2 Clone the Repository

```bash
git clone <your-github-repository-url>
cd CampusVerse-Growth-Center
```

### 13.3 Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it using Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 13.4 Install Dependencies

```bash
pip install -r requirements.txt
```

The required packages are:

- streamlit
- pandas
- openpyxl
- plotly
- python-dotenv
- google-genai

SQLite is included with Python and does not require a separate installation.

### 13.5 Configure the Gemini API Key

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Do not publish the `.env` file or expose the API key in source code.

### 13.6 Add the Dataset

Place the supplied workbook at:

```text
data/raw/Attendee Dataset.xlsx
```

### 13.7 Run the Application

```bash
streamlit run app.py
```

The application should open in a browser, usually at:

`http://localhost:8501`

The SQLite database is created and initialized by the application.

## 14. AI and Decision-Support Guardrails

The AI Growth Analyst is designed to distinguish between:

- **Observations:** Findings directly supported by available data.
- **Hypotheses:** Possible explanations that require validation.
- **Validation:** Experiments or additional analysis needed to test hypotheses.

The analyst is instructed not to invent unavailable metrics or present correlation and attribution as proof of causation.

AI-generated task suggestions require human approval before being added to the Execution Tracker.

The AI analyst depends on external Gemini API availability, rate limits, and usage quotas. Recommendations should be reviewed before business decisions are made.

## 15. Known Limitations and Future Scope

### 15.1 Current Limitations

- Historical data represents the supplied CampusFest 2025 case dataset, not independently verified market-wide research.
- Campaign records entered in the Campaign Manager may be demonstration inputs and should not be interpreted as actual CampusVerse 2027 results.
- Historical channel attribution does not establish causal or incremental impact.
- Planning conversion rates are assumptions based on historical performance and may change.
- The assumed venue capacity requires operational validation.
- The AI analyst depends on external API availability and usage quotas.
- The application is a local prototype, not a production multi-user deployment.
- Chat history and application records are stored in a local SQLite database.

### 15.2 Future Enhancements

- Integrate live registration and ticketing data.
- Add college-level acquisition and engagement analytics.
- Introduce campaign-level A/B testing and holdout experiments.
- Build automated performance alerts.
- Add role-based access and multi-user support.
- Develop predictive attendance and budget forecasting.
- Improve AI-generated recommendations using live campaign and attendance data.

## 16. Project Objective and Submission Context

CampusVerse Growth Center demonstrates how product thinking, growth analytics, campaign measurement, execution management, and AI-assisted decision support can be combined into a unified event growth platform.

The project focuses on improving unique verified attendee acquisition through measurable growth initiatives, evidence-based channel prioritization, and continuous performance monitoring.

**Project:** CampusVerse Growth Center  
**Event Concept:** CampusVerse 2027  
**Challenge:** Attendee Growth  
**Location:** Hyderabad  
**Duration:** Two-day inter-college cultural festival  
**Category:** Product Management | Growth Analytics | AI-assisted Decision Support  
**Status:** Working prototype

---

## Demo Access

**Application Demo:** http://localhost:8501/