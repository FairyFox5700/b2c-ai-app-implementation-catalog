# 107 runnable B2C AI application profiles

Each folder is an independently runnable local web application backed by the shared tested host. The profile changes the purpose, flow, tools, approval behavior, diagram and explanation while the host consistently applies validation, grounding, policy, approval, idempotency and audit stages.

## Run any application

```bash
cd apps/001-personal-shopping-assistant
dotnet run --project ../../src/B2CAppHost/B2CAppHost.csproj -- --profile app.json
```

## Applications

### Commerce Retail

- [001 — Personal shopping assistant](001-personal-shopping-assistant/README.md)
- [002 — Fashion and styling assistant](002-fashion-and-styling-assistant/README.md)
- [003 — Personal wardrobe assistant](003-personal-wardrobe-assistant/README.md)
- [004 — Product discovery assistant](004-product-discovery-assistant/README.md)
- [005 — Product comparison assistant](005-product-comparison-assistant/README.md)
- [006 — Gift recommendation assistant](006-gift-recommendation-assistant/README.md)
- [007 — Visual product-search app](007-visual-product-search-app/README.md)
- [008 — Shopping-cart assistant](008-shopping-cart-assistant/README.md)
- [009 — Checkout assistant](009-checkout-assistant/README.md)
- [010 — Order-tracking assistant](010-order-tracking-assistant/README.md)
- [011 — Delivery-exception assistant](011-delivery-exception-assistant/README.md)
- [012 — Returns and refunds assistant](012-returns-and-refunds-assistant/README.md)
- [013 — E-commerce customer-support agent](013-e-commerce-customer-support-agent/README.md)
- [014 — Subscription-management assistant](014-subscription-management-assistant/README.md)
- [015 — Loyalty and rewards assistant](015-loyalty-and-rewards-assistant/README.md)
- [016 — Personalized promotion assistant](016-personalized-promotion-assistant/README.md)
### Food Dining

- [017 — Grocery-shopping assistant](017-grocery-shopping-assistant/README.md)
- [018 — Meal-planning coach](018-meal-planning-coach/README.md)
- [019 — Recipe assistant](019-recipe-assistant/README.md)
- [020 — Nutrition coach](020-nutrition-coach/README.md)
- [021 — Restaurant recommendation assistant](021-restaurant-recommendation-assistant/README.md)
- [022 — Restaurant reservation assistant](022-restaurant-reservation-assistant/README.md)
- [023 — Food-ordering agent](023-food-ordering-agent/README.md)
### Travel Events

- [024 — Travel-planning assistant](024-travel-planning-assistant/README.md)
- [025 — Flight-search assistant](025-flight-search-assistant/README.md)
- [026 — Hotel recommendation assistant](026-hotel-recommendation-assistant/README.md)
- [027 — Trip-booking assistant](027-trip-booking-assistant/README.md)
- [028 — Itinerary generator](028-itinerary-generator/README.md)
- [029 — Travel-disruption assistant](029-travel-disruption-assistant/README.md)
- [030 — Local activity concierge](030-local-activity-concierge/README.md)
- [031 — Event-planning assistant](031-event-planning-assistant/README.md)
- [032 — Ticket-discovery assistant](032-ticket-discovery-assistant/README.md)
### Home Property

- [033 — Home-services booking assistant](033-home-services-booking-assistant/README.md)
- [034 — Home-repair diagnostic assistant](034-home-repair-diagnostic-assistant/README.md)
- [035 — Property-search assistant](035-property-search-assistant/README.md)
- [036 — Rental assistant](036-rental-assistant/README.md)
- [037 — Moving and relocation assistant](037-moving-and-relocation-assistant/README.md)
- [038 — Interior-design assistant](038-interior-design-assistant/README.md)
- [039 — Smart-home support assistant](039-smart-home-support-assistant/README.md)
### Finance Legal Automotive

- [040 — Personal finance coach](040-personal-finance-coach/README.md)
- [041 — Budget-planning assistant](041-budget-planning-assistant/README.md)
- [042 — Spending-analysis assistant](042-spending-analysis-assistant/README.md)
- [043 — Savings-goal coach](043-savings-goal-coach/README.md)
- [044 — Insurance-policy assistant](044-insurance-policy-assistant/README.md)
- [045 — Insurance-claim assistant](045-insurance-claim-assistant/README.md)
- [046 — Consumer contract explainer](046-consumer-contract-explainer/README.md)
- [047 — Tax-document organizer](047-tax-document-organizer/README.md)
- [048 — Car-buying assistant](048-car-buying-assistant/README.md)
- [049 — Vehicle comparison assistant](049-vehicle-comparison-assistant/README.md)
- [050 — Vehicle-maintenance assistant](050-vehicle-maintenance-assistant/README.md)
### Health Wellness Pets

- [051 — Fitness coach](051-fitness-coach/README.md)
- [052 — Workout-planning assistant](052-workout-planning-assistant/README.md)
- [053 — Wellness coach](053-wellness-coach/README.md)
- [054 — Sleep coach](054-sleep-coach/README.md)
- [055 — Habit-building assistant](055-habit-building-assistant/README.md)
- [056 — Skincare advisor](056-skincare-advisor/README.md)
- [057 — Beauty-product assistant](057-beauty-product-assistant/README.md)
- [058 — Medication reminder](058-medication-reminder/README.md)
- [059 — Healthcare navigation assistant](059-healthcare-navigation-assistant/README.md)
- [060 — Appointment-booking assistant](060-appointment-booking-assistant/README.md)
- [061 — Symptom-intake assistant](061-symptom-intake-assistant/README.md)
- [062 — Mental-wellness journaling assistant](062-mental-wellness-journaling-assistant/README.md)
- [063 — Pet-care assistant](063-pet-care-assistant/README.md)
- [064 — Veterinary appointment assistant](064-veterinary-appointment-assistant/README.md)
- [065 — Pet-product recommendation assistant](065-pet-product-recommendation-assistant/README.md)
### Education Learning

- [066 — Language-learning tutor](066-language-learning-tutor/README.md)
- [067 — Study assistant](067-study-assistant/README.md)
- [068 — Homework tutor](068-homework-tutor/README.md)
- [069 — Exam-preparation coach](069-exam-preparation-coach/README.md)
- [070 — Reading assistant](070-reading-assistant/README.md)
- [071 — Educational quiz generator](071-educational-quiz-generator/README.md)
### Career Productivity Family

- [072 — Career-planning assistant](072-career-planning-assistant/README.md)
- [073 — CV and résumé assistant](073-cv-and-resume-assistant/README.md)
- [074 — Interview-practice coach](074-interview-practice-coach/README.md)
- [075 — Job-search assistant](075-job-search-assistant/README.md)
- [076 — Personal productivity assistant](076-personal-productivity-assistant/README.md)
- [077 — Daily-planning assistant](077-daily-planning-assistant/README.md)
- [078 — Email-writing assistant](078-email-writing-assistant/README.md)
- [079 — Personal knowledge assistant](079-personal-knowledge-assistant/README.md)
- [080 — Family schedule assistant](080-family-schedule-assistant/README.md)
- [081 — Parenting assistant](081-parenting-assistant/README.md)
- [082 — Baby-care tracker](082-baby-care-tracker/README.md)
- [083 — Elder-care coordination assistant](083-elder-care-coordination-assistant/README.md)
- [084 — Accessible-living assistant](084-accessible-living-assistant/README.md)
### Technology Sustainability

- [085 — Consumer technical-support agent](085-consumer-technical-support-agent/README.md)
- [086 — Device-setup assistant](086-device-setup-assistant/README.md)
- [087 — Troubleshooting assistant](087-troubleshooting-assistant/README.md)
- [088 — Telecom-plan assistant](088-telecom-plan-assistant/README.md)
- [089 — Energy-plan comparison assistant](089-energy-plan-comparison-assistant/README.md)
- [090 — Sustainability coach](090-sustainability-coach/README.md)
- [091 — Carbon-footprint assistant](091-carbon-footprint-assistant/README.md)
- [092 — Gardening assistant](092-gardening-assistant/README.md)
- [093 — Plant-diagnosis assistant](093-plant-diagnosis-assistant/README.md)
### Creative Social Public

- [094 — Photography coach](094-photography-coach/README.md)
- [095 — Creative-writing assistant](095-creative-writing-assistant/README.md)
- [096 — Music-discovery assistant](096-music-discovery-assistant/README.md)
- [097 — Book-recommendation assistant](097-book-recommendation-assistant/README.md)
- [098 — Movie and streaming assistant](098-movie-and-streaming-assistant/README.md)
- [099 — Gaming assistant](099-gaming-assistant/README.md)
- [100 — Social-event assistant](100-social-event-assistant/README.md)
- [101 — Dating-planning assistant](101-dating-planning-assistant/README.md)
- [102 — Wedding-planning assistant](102-wedding-planning-assistant/README.md)
- [103 — Personal safety assistant](103-personal-safety-assistant/README.md)
- [104 — Emergency-preparedness assistant](104-emergency-preparedness-assistant/README.md)
- [105 — Citizen-services navigator](105-citizen-services-navigator/README.md)
- [106 — Immigration-document organizer](106-immigration-document-organizer/README.md)
- [107 — Consumer complaint assistant](107-consumer-complaint-assistant/README.md)

## Implementation boundary

These applications run without API keys in deterministic demo mode. They execute the real policy/approval/audit workflow but use generated domain profiles rather than live provider calls. For production, replace `IAgentPlanner` and domain tool adapters with Microsoft Foundry, Agent Framework, MCP, OpenAPI or application APIs.
