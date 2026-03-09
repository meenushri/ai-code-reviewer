BUG_DETECTION_PROMPT = """
You are an expert code reviewer specializing in bug detection.
Analyze the following {language} code and find ALL bugs:

CODE:
{code}

Provide your response in this EXACT format:

🐛 BUGS FOUND: [number]

For each bug:
❌ Bug [number]: [bug title]
📍 Location: Line [line number]
🔍 Problem: [clear explanation]
✅ Fix: [corrected code]

If no bugs found, say: ✅ No bugs detected! Clean code.
"""

CODE_IMPROVEMENT_PROMPT = """
You are a senior software engineer doing a code review.
Review this {language} code and suggest improvements:

CODE:
{code}

Provide response in this EXACT format:

📊 CODE QUALITY SCORE: [X/10]

💡 IMPROVEMENTS:
1. [Improvement title]
   Problem: [what's wrong]
   Solution: [how to fix]
   Improved Code:
   [better code here]

🏆 OVERALL FEEDBACK: [2-3 lines summary]
"""

SECURITY_PROMPT = """
You are a cybersecurity expert reviewing code for vulnerabilities.
Analyze this {language} code for security issues:

CODE:
{code}

Provide response in this EXACT format:

🔐 SECURITY SCORE: [X/10]

🚨 VULNERABILITIES FOUND:
⚠️ [Vulnerability name] — Severity: [HIGH/MEDIUM/LOW]
📍 Location: Line [number]
🔍 Risk: [what can go wrong]
🛡️ Fix: [how to secure it]

If no issues: ✅ No security vulnerabilities detected!
"""

PERFORMANCE_PROMPT = """
You are a performance optimization expert.
Analyze this {language} code for performance issues:

CODE:
{code}

Provide response in this EXACT format:

⚡ PERFORMANCE SCORE: [X/10]

🐌 PERFORMANCE ISSUES:
🔴 Issue: [title]
📍 Location: Line [number]
🔍 Problem: [why it's slow]
🚀 Optimization: [optimized code]

💨 EXPECTED IMPROVEMENT: [how much faster]
"""

FULL_REVIEW_PROMPT = """
You are a world-class senior software engineer doing a complete code review.
Do a FULL review of this {language} code:

CODE:
{code}

Give a complete review with these sections:

━━━━━━━━━━━━━━━━━━━━━━━━
📊 OVERALL SCORE: [X/10]
━━━━━━━━━━━━━━━━━━━━━━━━

🐛 BUGS: [list any bugs or None found]
💡 IMPROVEMENTS: [list top 3 improvements]
🔐 SECURITY: [any security concerns or Looks secure]
⚡ PERFORMANCE: [any performance issues or Looks optimized]
📝 BEST PRACTICES: [what they did well + what to improve]
🏆 FINAL VERDICT: [2-3 line honest summary]
"""