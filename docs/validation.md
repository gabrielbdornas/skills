# Collection validation

Validation follows the changed skill and the behavior affected by the change.
There is no collection-wide runtime, linter, or behavioral test suite required by every skill.

## Review a change

Check that the skill's metadata identifies its purpose and when it should be used.
Verify that bundled links resolve and that individually installed skills do not require files outside their own folder.
Confirm that required tools, optional tools, and setup permissions are documented accurately.
Run the changed skill's documented checks when the change affects the behavior they cover.
For documentation moves, check resource paths, command working directories, and test discovery.

Report the commands run, their results, and checks that could not be performed.
A format validator does not establish that an agent follows instructions correctly.
Passing one skill's tests says nothing about another skill.

## Skill validation procedures

| Skill | Procedure |
| --- | --- |
| [markdown-writing](../skills/markdown-writing/README.md) | [Markdown writing validation](../skills/markdown-writing/references/validation.md) |

## Agent application compatibility evidence

Distinguish these checks when reporting support:

-   Filesystem registration resolves to the intended files.
-   A fresh session in the agent application discovers and loads the skill.
-   A realistic task produces the expected result within the authorized scope.

Record the application version and relevant environment when testing compatibility.
Do not describe a live invocation as tested merely because a symbolic link resolves.
Keep domain-specific scenarios and results with the skill they validate.

## Collection documentation review

Root instructions must still make sense when the collection gains skills for unrelated domains.
Named skills belong in catalogs and navigation links, not as the assumed subject of general procedures.
Keep contributor requirements in `AGENTS.md` and skill usage instructions in the corresponding skill folder.
