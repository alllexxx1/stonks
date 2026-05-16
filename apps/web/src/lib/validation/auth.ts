import { z } from "zod";

export const registerSchema = z.object({
  email: z.string().email(),
  displayName: z.string().min(2).max(120),
  password: z.string().min(12).max(256),
});

export const loginSchema = z.object({
  email: z.string().email(),
  password: z.string().min(1).max(256),
});
