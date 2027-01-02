| Model      | Quant  | ctx  | Prefill tok/s | Gen tok/s | VRAM     | Temp |
| ---------- | ------ | ---- | ------------- | --------- | -------- | ---- |
| Qwen3.5-4B | Q4_K_M | 8192 | 72.14         | 65.49     | 4108 MiB | 39   |

## iq4xs-16k

=== iq4xs-16k / short 69.4s | prefill 0 | gen 42 tok/s

- **Definition**: The Price-to-Earnings (P/E) ratio is a valuation metric calculated by dividing a company's current stock price by its earnings per share (EPS), essentially showing how much investors are willing to pay for $1 of the company's earnings.
- **Valuation Benchmark**: It matters because it allows investors to compare a stock's price relative to its earnings against peers or its own historical averages, helping to determine if a stock is potentially overvalued or undervalued.
- **Growth Expectations**: A high P/E ratio often signals that investors expect strong future growth, while a low P/E may indicate a value opportunity or underlying concerns about the company's financial health or prospects.

=== iq4xs-16k / long 16.9s | prefill 154 | gen 41 tok/s
Based on the provided text, here are the four key requirements for distributing modified versions of the software:

- **Pass on freedoms:** You must pass on to recipients the same freedoms you received, ensuring they can also share and change the software (Section 0, Preamble).
- **Provide source code:** You must make sure recipients receive or can get the corresponding source code for the modified work (Section 0, Preamble).
- **Display terms:** You must show recipients the license terms so they know their rights, typically via "Appropriate Legal Notices" in an interactive interface (Section 0).
- **Mark modifications:** You must mark modified versions as changed so that problems in your version are not erroneously attributed to the authors of previous versions (Preamble).

=== iq4xs-16k / reason 38.3s | prefill 130 | gen 40 tok/s

### Portfolio Return Calculation

To find the portfolio return, we calculate the weighted average of the individual returns.

**Formula:**
$$ \text{Portfolio Return} = (\text{Weight}\_A \times \text{Return}\_A) + (\text{Weight}\_B \times \text{Return}\_B) + (\text{Weight}\_C \times \text{Return}\_C) $$

**Working:**

- **Holding A:** $50\% \times 10\% = \mathbf{+5.0\%}$
- **Holding B:** $30\% \times -5\% = \mathbf{-1.5\%}$
- **Holding C:** $20\% \times 2\% = \mathbf{+0.4\%}$

**Total:**
$$ +5.0\% - 1.5\% + 0.4\% = \mathbf{+3.9\%} $$

---

### Which Holding Drove It?

**Holding A** drove the portfolio return.

**Reasoning:**
While Holding A had the highest percentage return (+10%), it also had the highest weight (5

## q4km-8k

=== q4km-8k / short 91.9s | prefill 0 | gen 39 tok/s

- **Definition**: The Price-to-Earnings (P/E) ratio is a valuation metric calculated by dividing a company's current share price by its earnings per share (EPS), effectively showing how much investors are willing to pay for every dollar of the company's earnings.
- **Valuation Benchmark**: It matters because it allows investors to compare a stock's current price against its historical earnings and those of competitors, helping to determine if a stock is potentially overvalued (high P/E) or undervalued (low P/E) relative to its peers.
- **Growth Expectations**: The ratio serves as a proxy for market sentiment regarding future growth; a high P/E often signals that investors expect rapid future earnings expansion, while a low P/E might indicate skepticism about future performance or a "value" opportunity.

=== q4km-8k / long 17.1s | prefill 153 | gen 36 tok/s
Based on the provided text, here are the four key requirements when distributing modified versions of the software:

- **Pass on freedoms and source code:** You must pass on to recipients the same freedoms you received and ensure they receive or can get the source code (Section 0, Section 3).
- **Display license terms:** You must show recipients the license terms so they know their rights (Section 0).
- **Mark modified versions:** You must mark modified versions as changed so that problems are not erroneously attributed to the authors of previous versions (Section 0).
- **Prohibit patent usage:** You must ensure that patents cannot be used to render the program non-free (Section 0).

=== q4km-8k / reason 33.9s | prefill 129 | gen 34 tok/s

### Portfolio Return Calculation

To find the portfolio return, we calculate the weighted contribution of each holding and sum them up.

**Formula:**
$$ \text{Portfolio Return} = \sum (\text{Weight} \times \text{Return}) $$

**Working:**

1.  **Holding A:** $50\% \times 10\% = 0.50 \times 10 = \mathbf{+5.0\%}$
2.  **Holding B:** $30\% \times -5\% = 0.30 \times -5 = \mathbf{-1.5\%}$
3.  **Holding C:** $20\% \times 2\% = 0.20 \times 2 = \mathbf{+0.4\%}$

**Total Portfolio Return:**
$$ +5.0\% - 1.5\% + 0.4\% = \mathbf{+3.9\%} $$

---

### Which holding drove it?

**Holding A** drove the portfolio return.

**Reasoning:**
While Holding A had the highest percentage gain (+10%), it also had the highest weight (50%). Its contribution to the total portfolio was **+5.0%**, which was significantly larger than Holding C's contribution (+0.4%) and completely offset the drag from Holding B (-1.5%). Without Holding A, the portfolio would have lost value.

### Quality (3 fixed prompts)

IQ4_XS@16k and Q4_K_M@8k: equivalent quality; both correct on reasoning (+3.9%).
Long-doc citations limited by truncated input (9k chars).

### Decision

Nightly investment model: **Qwen3.5-9B IQ4_XS, -ngl 99, f16 KV, no -fa, -c 16384**
Reason: fastest decode (42.8 → 26.5 tok/s at 16k), fully on GPU, fits 16k, quality ≈ Q4_K_M.

### Lessons (Turing / 1660 Ti)

- Avoid -fa and quantized KV (q8_0): ~2× slower decode.
- Offloading layers to CPU halves speed per ~4 layers; avoid.
- Q4_K_M OOMs at 16k due to the compute buffer, not the KV cache.

## llama-swap (SCRUM-22)

Image `ghcr.io/mostlygeek/llama-swap:v277-cuda-b12808`. Models: `qwen-4b-vl` (preloaded, no TTL), `qwen-9b` (TTL 120 s). One group, `swap: true`.

| Request                                 | Time  | Notes                           |
| --------------------------------------- | ----- | ------------------------------- |
| 4B loaded → request `qwen-9b` (swap)    | 3.1 s | unload 4B + load 9B + 16 tokens |
| 9B loaded → request `qwen-4b-vl` (swap) | 2.8 s | unload 9B + load 4B + 16 tokens |

- **Caveat:** both runs were warm-cache. The GGUF files were probably still in the page cache (RAM), so the numbers exclude NVMe read time. A first load after reboot will be slower and has not been measured yet.
- VRAM: never both models resident. After the 9B TTL, VRAM dropped to about 1 MiB.
- 4B is **not** reloaded automatically when 9B unloads; it loads on the next request. The nightly job should send a final `qwen-4b-vl` request to restore it (SCRUM-31/43).
- Both replies had empty `content` with the text in `reasoning_content` (`finish_reason: length` at `max_tokens` 16): hidden thinking is still on. Fix in D10 follow-up (`--reasoning-budget 0` or a no-think entry).

## Monitoring RAM cost (SCRUM-27, 2027-01-02)

Grafana 267 MiB + Prometheus 122 MiB + GPU exporter 47 MiB = ~437 MiB (~3%). 11 GiB available, 4B loaded.
