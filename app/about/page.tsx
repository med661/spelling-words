import type { Metadata } from "next";

export const metadata: Metadata = { title: "About IELTS Spell" };

export default function Page() {
  return (
    <div className="wrap narrow-lg prose">
      <h1>About IELTS Spell</h1>
      <p>IELTS Spell is a free study site that helps IELTS candidates learn the spelling of 100 high-value words. Each word has a short animated video that spells it letter by letter, a pronunciation guide, a memory tip and a dictation box.</p>
      <h2>Why spelling?</h2>
      <p>In Listening and Writing, a misspelled answer is marked wrong even when you understood it. Words such as receive, weight, neighbour, February and Wednesday cause many lost marks, so we start with the patterns that confuse learners most, especially the A / E / I vowel groups.</p>
      <h2>How to use the site</h2>
      <ul>
        <li>Pick a word from the list, watch the video and listen to the voice.</li>
        <li>Write the word from dictation and check your answer.</li>
        <li>Run a 10-word practice round every day and review the words you missed.</li>
        <li>Read the skill guides for Listening, Reading, Writing and Speaking.</li>
      </ul>
      <h2>Independent site</h2>
      <p>IELTS is a trademark of its owners. IELTS Spell is not affiliated with, endorsed or approved by the British Council, IDP: IELTS Australia or Cambridge University Press &amp; Assessment. Our content is written for study purposes only.</p>
    </div>
  );
}
