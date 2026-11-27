export type Skill = {
  slug: string;
  title: string;
  icon: string;
  blurb: string;
  intro: string;
  tips: { title: string; body: string }[];
  mistakes: string[];
  routine: string[];
  /** Word slugs from data/words.json that matter most for this skill. */
  words: string[];
};

export const skills: Skill[] = [
  {
    slug: "listening",
    title: "Listening",
    icon: "🎧",
    blurb: "Catch the exact spelling of names, numbers and key words while the audio plays.",
    intro:
      "IELTS Listening has 4 sections and 40 questions. Answers must be spelled correctly, so every wrong letter costs a mark, even when you understood the speaker.",
    tips: [
      { title: "Read the questions first", body: "Use the pause before each section to underline key words and guess the type of answer: a number, a name, a place or a date." },
      { title: "Write while you listen", body: "Do not wait for the speaker to finish. Write the word as you hear it, then fix the spelling in the transfer time at the end." },
      { title: "Watch the spelling of names", body: "When a speaker spells a name, write each letter at once. Learn how English letters sound: A, E and I are the ones learners confuse most." },
      { title: "Check singular and plural", body: "A missing -s is a wrong answer. Check the question for a or an, and for words like 'both' or 'several'." },
      { title: "Respect the word limit", body: "'NO MORE THAN TWO WORDS' means three words are marked wrong. Count them before you move on." },
    ],
    mistakes: [
      "Mixing up ei and ie (receive, believe, weight, friend).",
      "Writing the British word as the American one, or the reverse (neighbour / neighbor). Pick one style and keep it for the whole test.",
      "Leaving silent letters out (Wednesday, February, headache).",
    ],
    routine: [
      "Play a word, close your eyes, and write it before you look.",
      "Say the letters out loud after you type the word.",
      "Repeat any missed word the next day.",
    ],
    words: ["receive", "believe", "weight", "friend", "neighbour", "wednesday", "february", "headache", "audience", "library"],
  },
  {
    slug: "reading",
    title: "Reading",
    icon: "📖",
    blurb: "Build the vocabulary you need to read academic texts faster.",
    intro:
      "IELTS Reading has 3 passages and 40 questions in 60 minutes. The fastest way to improve is to know common academic words by sight and to spell the answer exactly as it appears in the passage.",
    tips: [
      { title: "Skim, then scan", body: "Spend about a minute on the title, headings and first lines of each paragraph. Then scan for the key words from each question." },
      { title: "Copy answers exactly", body: "Fill-in-the-blank answers come straight from the passage. Copy the spelling you see and do not change the word form." },
      { title: "Watch the time", body: "Give each passage about 20 minutes. If a question takes more than a minute and a half, mark it and come back." },
      { title: "Learn word families", body: "Learn develop / development / developing together. Passages often use a different form from the question." },
      { title: "Do not panic at new words", body: "You rarely need every word. Use the words around it to guess the meaning and carry on." },
    ],
    mistakes: [
      "Spending ten minutes on one hard question.",
      "Changing a word from the passage (government to governments).",
      "Answering from your own opinion instead of from the text.",
    ],
    routine: [
      "Read one short English article every day and note five new words.",
      "Study 5 words a day in the word list and finish the set in 20 days.",
      "Practise skimming with a timer.",
    ],
    words: ["significant", "approximately", "environment", "government", "research", "resource", "population", "technology", "communication", "traditional"],
  },
  {
    slug: "writing",
    title: "Writing",
    icon: "✍️",
    blurb: "Use accurate spelling and strong vocabulary in Task 1 and Task 2.",
    intro:
      "IELTS Writing has two tasks: Task 1 (150 words, describe a chart or process) and Task 2 (250 words, an essay). Spelling and vocabulary make up a quarter of your Lexical Resource score, so accurate words matter.",
    tips: [
      { title: "Plan for five minutes", body: "Write down your main points before you start. A clear plan gives you a clear essay and saves rewriting time." },
      { title: "Use precise Task 1 words", body: "Describe change with words such as increase, decrease, fluctuate, dramatically and approximately, and use percentage and proportion correctly." },
      { title: "Answer the question asked", body: "Underline the task words (discuss, agree or disagree, advantages and disadvantages) and cover each part." },
      { title: "Keep one paragraph, one idea", body: "Start with a topic sentence, add an explanation and finish with an example." },
      { title: "Leave two minutes to proofread", body: "Check spelling, plurals, verb endings and punctuation. Many band points are lost to small errors." },
    ],
    mistakes: [
      "Spelling the same word two ways in one essay.",
      "Repeating the same word many times instead of using a synonym.",
      "Going under the word count.",
    ],
    routine: [
      "Learn the Task 1 vocabulary set, then write one short chart summary a day.",
      "Check each essay for your three most common spelling errors.",
      "Keep a personal list of words you missed and rewrite them.",
    ],
    words: ["percentage", "increase", "decrease", "fluctuate", "dramatically", "proportion", "respectively", "throughout", "compared", "whereas", "advantage", "disadvantage"],
  },
  {
    slug: "speaking",
    title: "Speaking",
    icon: "🗣️",
    blurb: "Pronounce difficult words clearly and speak with confidence.",
    intro:
      "IELTS Speaking is an 11 to 14 minute conversation with an examiner in three parts. Clear pronunciation, natural rhythm and a wide vocabulary raise your band score.",
    tips: [
      { title: "Say the word in syllables", body: "Break long words down: com-for-ta-ble, veg-e-ta-ble, in-ter-est-ing. Stress the capitalised part of the pronunciation shown on each word page." },
      { title: "Extend your answers", body: "Give an answer, a reason and an example. One-word answers lose marks." },
      { title: "Do not memorise scripts", body: "Examiners notice memorised answers. Learn ideas and useful phrases instead." },
      { title: "It is fine to pause", body: "Say 'let me think' rather than an empty 'um'. A short pause sounds more fluent than a nervous filler." },
      { title: "Record yourself", body: "Listen back and compare with the word voice in this app. Notice sounds you skip." },
    ],
    mistakes: [
      "Skipping the middle sounds (inter-est-ing, not intresting; Wed-nes-day, not Wensday).",
      "Speaking too fast and losing clarity.",
      "Using only simple words when you know better ones.",
    ],
    routine: [
      "Play the word, say it, then record it and compare.",
      "Talk for two minutes a day about a topic: your home, work, hobbies.",
      "Use five new words from this app in your next conversation.",
    ],
    words: ["comfortable", "vegetable", "interesting", "wednesday", "february", "library", "particularly", "responsibility", "opportunity", "environment"],
  },
];

export function getSkill(slug: string) {
  return skills.find((s) => s.slug === slug);
}
