export type ThemeId =
  | "band65" | "band7" | "family" | "technology" | "health" | "environment" | "education"
  | "work" | "travel" | "society" | "charts"
  | "food" | "housing" | "media" | "money" | "sport" | "arts" | "weather"
  | "government" | "language" | "crime" | "science" | "animals" | "psychology" | "global" | "places"
  | "numbers" | "days" | "time" | "vowels";

export type Theme = {
  id: ThemeId;
  title: string;
  icon: string;
  blurb: string;
  /** Typical IELTS questions where this theme appears. */
  topics: string[];
};

export const themes: Theme[] = [
  { id: "band65", title: "Band 6.5 Essentials", icon: "🎯", blurb: "Linking, opinion and topic words that lift your Writing and Speaking score.", topics: ["Writing Task 2: link ideas with however, moreover, consequently", "Writing Task 2: give opinions with argue, claim, suggest, conclude", "Speaking Part 3: say it with impact, issue, factor, priority", "Collocations to learn with them: raise awareness, take measures, play a role, pose a threat, make a decision"] },
  { id: "band7", title: "Band 7 Essentials", icon: "🚀", blurb: "Precise, academic words and hedging language for higher Writing and Speaking scores.", topics: ["Writing Task 2: hedge claims with arguably, presumably, predominantly", "Writing Task 2: show cause and effect with undermine, hinder, enhance, accelerate", "Speaking Part 3: give mature opinions with dilemma, implication, consensus", "Collocations to learn with them: widespread concern, detrimental effect, fundamental change, unprecedented growth"] },
  { id: "family", title: "Family & Relationships", icon: "👨‍👩‍👧", blurb: "Words for people, home life and friendships.", topics: ["Speaking Part 1: your family and home", "Writing Task 2: how parents raise children", "Listening: a student describing a host family"] },
  { id: "technology", title: "Technology", icon: "💻", blurb: "Computers, the internet and new inventions.", topics: ["Writing Task 2: technology and daily life", "Speaking Part 3: how technology changes work", "Reading: the history of an invention"] },
  { id: "health", title: "Health & Fitness", icon: "🩺", blurb: "Body, diet, exercise and medicine.", topics: ["Writing Task 2: government and public health", "Speaking Part 2: a healthy habit you have", "Listening: booking a doctor or gym"] },
  { id: "environment", title: "Environment", icon: "🌍", blurb: "Climate, pollution, nature and energy.", topics: ["Writing Task 2: causes and solutions of pollution", "Reading: endangered species", "Speaking Part 3: protecting the planet"] },
  { id: "education", title: "Education & Study", icon: "🎓", blurb: "Schools, universities, learning and exams.", topics: ["Writing Task 2: online or classroom learning", "Listening Section 3: a tutor and a student", "Speaking Part 1: your studies"] },
  { id: "work", title: "Work & Careers", icon: "💼", blurb: "Jobs, pay, the economy and responsibility.", topics: ["Writing Task 2: job satisfaction and salary", "Speaking Part 1: your job", "Listening Section 1: a job application call"] },
  { id: "travel", title: "Travel & Transport", icon: "✈️", blurb: "Journeys, tourism, places to stay and daily words.", topics: ["Listening Section 1: booking a hotel or trip", "Writing Task 2: tourism and local culture", "Speaking Part 2: a journey you remember"] },
  { id: "society", title: "Society & Culture", icon: "🎭", blurb: "Government, community, crime and traditions.", topics: ["Writing Task 2: crime and punishment", "Reading: changes in society", "Speaking Part 3: traditions and culture"] },
  { id: "charts", title: "Charts & Data", icon: "📊", blurb: "Task 1 vocabulary for graphs, tables and trends.", topics: ["Writing Task 1: line graph over time", "Writing Task 1: bar chart comparison", "Writing Task 1: pie chart percentages"] },
  { id: "food", title: "Food & Cooking", icon: "🍲", blurb: "Meals, ingredients, restaurants and eating habits.", topics: ["Speaking Part 1: your favourite food", "Listening Section 1: booking a restaurant", "Writing Task 2: fast food and health"] },
  { id: "housing", title: "Housing & Cities", icon: "🏙️", blurb: "Homes, neighbourhoods, renting and city life.", topics: ["Speaking Part 1: your home or hometown", "Listening Section 1: renting a flat", "Writing Task 2: traffic and city planning"] },
  { id: "media", title: "Media & Advertising", icon: "📰", blurb: "News, TV, celebrities and commercials.", topics: ["Writing Task 2: the influence of advertising", "Speaking Part 3: news and social media", "Reading: the history of the press"] },
  { id: "money", title: "Money & Shopping", icon: "💳", blurb: "Budgets, prices, saving and buying.", topics: ["Speaking Part 1: shopping habits", "Listening Section 1: a price or booking enquiry", "Writing Task 2: spending, saving and debt"] },
  { id: "sport", title: "Sport & Leisure", icon: "⚽", blurb: "Games, hobbies, teams and competition.", topics: ["Speaking Part 1: free time and hobbies", "Writing Task 2: professional sport and pay", "Listening Section 2: a sports club talk"] },
  { id: "arts", title: "Art, Music & Film", icon: "🎨", blurb: "Museums, concerts, creativity and performance.", topics: ["Speaking Part 2: a film, song or place of art", "Writing Task 2: funding for the arts", "Reading: the history of an art form"] },
  { id: "weather", title: "Weather & Seasons", icon: "⛅", blurb: "Forecasts, seasons and extreme weather.", topics: ["Speaking Part 1: the weather and seasons", "Listening: a travel or event weather report", "Reading: climate and extreme weather"] },
  { id: "language", title: "Language & Communication", icon: "💬", blurb: "Learning languages, speech and body language.", topics: ["Speaking Part 1: languages you speak", "Writing Task 2: a global language", "Reading: how languages change"] },
  { id: "crime", title: "Crime & Law", icon: "⚖️", blurb: "Police, courts, evidence and punishment.", topics: ["Writing Task 2: prison and punishment", "Listening: reporting a crime", "Reading: law and justice"] },
  { id: "science", title: "Science & Space", icon: "🔬", blurb: "Experiments, discoveries and the universe.", topics: ["Reading: a scientific discovery", "Writing Task 2: spending on space exploration", "Speaking Part 3: science and daily life"] },
  { id: "animals", title: "Animals & Nature", icon: "🦁", blurb: "Wildlife, pets, farming and protecting species.", topics: ["Reading: animal behaviour or migration", "Speaking Part 1: pets and animals", "Writing Task 2: zoos and endangered animals"] },
  { id: "psychology", title: "Psychology & Behaviour", icon: "🧠", blurb: "Memory, habits, emotion and personality.", topics: ["Reading: how memory works", "Speaking Part 2: a person you admire", "Writing Task 2: nature or upbringing"] },
  { id: "global", title: "Globalisation & Trade", icon: "🌐", blurb: "International business, trade and cooperation.", topics: ["Writing Task 2: global companies and local culture", "Reading: the effects of trade", "Speaking Part 3: the world economy"] },
  { id: "places", title: "People & Places", icon: "📍", blurb: "Adjectives for describing a person, a place or an event.", topics: ["Speaking Part 2: describe a place you visited", "Speaking Part 2: describe a memorable event", "Listening Section 2: a tour guide talk"] },
  { id: "government", title: "Government & Politics", icon: "🏛️", blurb: "Laws, leaders, elections and how countries are run.", topics: ["Writing Task 2: what governments should spend on", "Speaking Part 3: politics and young people", "Reading: how a political system developed"] },
  { id: "vowels", title: "A / E / I Words", icon: "🔤", blurb: "Words where the vowel is the trap: ie / ei, -ance / -ence, -ant / -ent and -able / -ible.", topics: ["Listening: spelling names and words you hear", "Writing: avoiding careless vowel mistakes", "Reading: spotting spelling patterns in new words"] },
  { id: "numbers", title: "Numbers", icon: "🔢", blurb: "Numbers, fractions and amounts that are easy to misspell.", topics: ["Listening: numbers, prices and phone numbers", "Writing Task 1: figures, fractions and percentages", "Reading: dates and statistics"] },
  { id: "days", title: "Days & Months", icon: "📅", blurb: "Days of the week, months and everyday time words.", topics: ["Listening: dates, bookings and timetables", "Speaking Part 1: your daily routine", "Writing Task 1: trends over months"] },
  { id: "time", title: "Time", icon: "⏰", blurb: "Hours, periods, frequency and time expressions.", topics: ["Writing Task 1: time periods and trends", "Speaking Part 2: a time you were busy", "Listening: schedules and appointments"] },
];

export function getTheme(id: string) {
  return themes.find((t) => t.id === id);
}
