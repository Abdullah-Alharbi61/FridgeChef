# title: FridgeChef
## author: Ethan
## brief description: 
- FridgeChef is a multimodal cooking assistant that builds and maintains a dynamic inventory of a user’s fridge using image and text input, then generates constraint-aware recipes based on real-time ingredient availability, dietary restrictions, and cuisine preferences. Unlike traditional recipe apps, FridgeChef adapts to incomplete or changing ingredient sets and reduces food waste by prioritizing what the user already has.

## key deliverables:
- Image-based ingredient detection (vision model or API)
- Text-based ingredient input fallback
- Persistent fridge inventory system with decay/updates over time
- Constraint-aware recipe generation (diet, cuisine, time, skill level)
- Ingredient normalization + deduplication system
- (AI Component) Multimodal ingredient detection system (image + text) that maintains a persistent inventory of the user’s fridge and generates constraint-aware recipes based on real-time availability, dietary restrictions, and cuisine preferences 
\[Optional\] Interactive cooking assistant that adapts recipes in real time based on user feedback (text/audio/image)

## sample user story:
I open FridgeChef and take a picture of my fridge. The app detects ingredients like eggs, spinach, and leftover chicken, and adds them to my existing fridge inventory. I select “quick meals” and “Asian cuisine,” and the app generates several recipes I can make immediately. I choose one and follow the steps. A few days later, I reopen the app without taking another photo, and it still remembers most of my ingredients, suggesting recipes that help me use items before they expire.
other similar apps:
- SuperCook, Plant Jammer

## First release Items:
P0: (2 weeks)
Feature: Populate fridge inventory:
- Manual option: input ingredients by hand (Ethan)
- Image option: input ingredients by taking photo of fridge then vision model analyzes (Paul, Ethan)
- have canonical name for each ingredient -- potential fields: name (canonical), expiration date, quantity
- Fridge storage: (Eric)
- store items based on broader tags (sriracha → hot sauce)
- UI home page + nav bar (Paul, Eric): 

UI components (first release)
home page
- should be designed to feel like a simple personal fridge
	- open and closing a door, shelves of food items, a "cool" feel
- large button option to take a photo
- scrollable trending food items

nav bar component:
- "your taste"
	- sets recommendation system preferences - if they want to: cook (fancy or anything), cook (healthy), cook (on a budget)
- "your fridge"
- notifications center
	- "you haven't updated your fridge in a bit! take a photo now to get recommendations"
