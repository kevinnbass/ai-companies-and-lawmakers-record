# A school can give an AI company 8 kinds of student records without asking the parents

**Anthropic's contract for American schools, in force since August 28, 2026, lists 8 kinds of information that may come in, among them discipline records, special education data, grades and names. It says that Anthropic will act as a "School Official". Under the federal student privacy law, FERPA, records can go to a school official without a parent's signed consent and without an entry in the list that parents may look at, if the conditions are met. The main one: the school keeps direct control over how the records are used and kept. In special education another federal rule applies: there the school must write down who got access, when and for what purpose.**

![Anthropic's contract with the words "discipline records", "special education data" and "School Official" marked, and the federal rule with the words "without the consent" marked](CARD.png)

![The rule for special education, with name, date and purpose marked, and the exception for a school official in the rule for other school records](CARD_2.png)

## What the contract lists

| Number | Kind of information, in the contract's words |
|---|---|
| 1 | information contained in a student's educational record |
| 2 | first and last name |
| 3 | email address |
| 4 | grades, evaluations, and test results |
| 5 | discipline records |
| 6 | special education data |
| 7 | student identifiers |
| 8 | documents or text submitted by the Customer containing information that personally identifies a student |

The sentence before the list says that these categories "may include" the eight and that the customer, the school, determines them. They overlap.

## Every number

| What | Number |
|---|---|
| Kinds of information the contract lists | 8 kinds |
| A school must show a parent the records within | 45 days |
| Anthropic tells the school about a breach within | 48 hours |

Claude for Teachers is free for teachers and schools through July 30, 2028. The federal rule on the list of who got the records was last changed in December 2008.

## Two lists, two laws

| | Ordinary school records | Special education records |
|---|---|---|
| Rule | FERPA, 34 CFR 99.32 | IDEA, 34 CFR 300.614 |
| What is written down | who asked for or got the records, and why | name, date and purpose |
| Who can be left out | school officials, the parent, anybody with written consent, directory information, certain court orders and subpoenas | parents and the school's authorized employees |

## What it means in plain words

- **The title decides.** An outside company can count as a school official if it does a job that the school would otherwise use employees for, if the school keeps direct control over the use and maintenance of the records, if the company uses them only for that purpose and follows the rules on passing them on, and if it meets the criteria in the school's yearly notice.
- **Then the signature isn't needed.** The Education Department's guide for parents names "software/application vendors" as an example.
- **The list can be silent.** The duty to write down who got the records doesn't apply to school officials.
- **The yearly notice is general.** It has to give the school's criteria for a school official. It doesn't have to come to each parent, and a school activities calendar is one of the guide's examples for a place.
- **Special education is different.** The rule there leaves out parents and authorized employees of the school. The words "school official" aren't in it.
- **Suspension.** Anthropic's policy asks for a qualified person's review when its AI gives a recommendation on suspending a student, and a student who gets that advice, or about whom the school decides by it, must be told that AI was used. The policy adds: "Users do not need to identify Anthropic, Claude, or the model used." The agreement of October 22, 2026 says that the teachers' academy will tell teachers not to use automated discipline recommendations based on an analysis of behavior.

## Three things to ask the school

1. Which AI companies do you treat as "school officials"? (The yearly notice must have the criteria: 34 CFR 99.7.)
2. Which of my child's records may they get, and who here said yes? (The contract leaves that to the school or the district.)
3. If my child is in special education: who is on the access list, since when, and for what? (34 CFR 300.614.)

## What the other side says

- **Training is forbidden.** "Anthropic may not train models on Customer Content from Services."
- **So is selling.** The contract forbids Anthropic to sell or share student data, as the privacy laws define it, and to use it for targeted advertising.
- **The school must have the right to do it.** It has to confirm that it has the authority, and the contract says that student data is under the school's control.
- **Teachers alone may not.** Without authorization from the school or district, Anthropic tells teachers to leave out information that identifies a student.
- **Students have no accounts in it.** Claude for Teachers is for educators.
- **Requests go to the school.** Anthropic forwards what a parent asks, and the school answers.
- **Anthropic logs what its own employees open.** That log is in Anthropic's systems.

## What speaks against a big reading

- A contract shows what may come in, not what did. None of these papers shows that any child's record was given to Anthropic.
- Anthropic isn't alone. Google's contract for schools calls Google a "School Official", too. Other companies aren't compared here.
- The exception is older than these AI products, and schools use it for many outside services.
- Schools are allowed to do this, and FERPA doesn't make them. A State or a district can have stricter rules, or a contract of its own.
- An agreement between Anthropic and the teachers' union's AI academy, announced in November 2026, adds rules, among them general information for families. The union says that it automatically covers Anthropic's existing agreements with districts that use Claude for Teachers.

More in `LIMITS.md`.

## Sources

1. Anthropic, "U.S. K-12 Terms of Service" with the Data Processing Agreement, August 28, 2026: https://www.anthropic.com/legal/k12-terms
2. U.S. Department of Education, "FERPA", the regulations: https://studentprivacy.ed.gov/ferpa
3. U.S. Department of Education, "A Parent Guide to the Family Educational Rights and Privacy Act (FERPA)", July 9, 2021: https://studentprivacy.ed.gov/sites/default/files/resource_document/file/A%20parent%20guide%20to%20ferpa_508.pdf
4. Anthropic, "Introducing Claude for Teachers", July 14, 2026, updated November 13, 2026: https://www.anthropic.com/news/claude-for-teachers
5. Anthropic, "Claude for Teachers: your data and our terms", December 3, 2026: https://support.claude.com/en/articles/15926041-claude-for-teachers-your-data-and-our-terms
6. Anthropic, "Usage Policy", December 8, 2026: https://www.anthropic.com/legal/aup
7. U.S. Department of Education, "IDEA and FERPA Crosswalk", August 24, 2022, page 23: https://studentprivacy.ed.gov/sites/default/files/resource_document/file/IDEA-FERPA%20Crosswalk_08242022.pdf
8. Google, "Google Workspace for Education Terms of Service", October 12, 2026, section 7.3 for the United States: https://workspace.google.com/terms/education_terms/
9. National Academy for AI Instruction and Anthropic, "AI Safety & Privacy Standard for Schools Memorandum of Agreement", October 22, 2026: https://www.aft.org/sites/default/files/media/documents/2026/Final_Signed_Anthropic_Agreeemnt_102226.pdf
10. American Federation of Teachers, press release, November 10, 2026: https://www.aft.org/press-release/aft-uft-and-anthropic-sign-binding-ai-safety-and-privacy-agreement-schools

## How to check

- `python3 build/count.py --check` cuts the contract's list into its parts and counts them, makes the three tables again from `sources/`, tests every number against the words it comes from and against this page, and stops on one changed digit.
- `python3 build/count.py --check --papers FOLDER` also looks up every passage in the pages that you saved yourself. Save them as `k12_terms.html`, `ferpa.html` and so on, the names are in the first column of `sources.tsv`. Save the text of the three PDFs as `parent_guide.txt`, `agreement.txt` and `crosswalk.txt`; of the crosswalk only the column "IDEA Part B" of page 23.
- `python3 build/draw.py` draws both cards (needs Pillow).
- `tables/3_all_passages.tsv` has every passage, each with its place.
