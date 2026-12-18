// From Google's docs: https://aistudio.google.com/docs/choosing-a-model#pair-models (checked 19 December 2026)
import { GoogleGenAI } from "@google/genai";

const client = new GoogleGenAI({});

// Turn 1: Use Carbon to diagnose a concurrency bug and design the fix.
const plan = await client.interactions.create({
  model: "gemini-4-carbon",
  input:
    "Identify the race conditions in a Redis-backed distributed lock " +
    "that renews TTL on a background thread, and outline a safe fix.",
});

// Turn 2: Hand the conversation to Helium to implement code and unit tests.
const implementation = await client.interactions.create({
  model: "gemini-helium",
  previous_interaction_id: plan.id,
  input: "Write the TypeScript implementation and Vitest suite for your proposed fix.",
});

console.log(implementation.output_text);
