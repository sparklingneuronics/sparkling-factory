# Proposed permission rules

Show the owner these additions before changing the project. Substitute the absolute main folder path for `<root>`. Keep unrelated rules and settings. These patterns cover common command forms only.

```json
{
  "permissions": {
    "ask": [
      "Bash(git merge *)",
      "Bash(git -C <root> merge *)",
      "Bash(git push *)",
      "Bash(git -* push)",
      "Bash(git -* push *)"
    ],
    "deny": [
      "Bash(git push *--force*)",
      "Bash(git push -f*)",
      "Bash(git push * -f*)",
      "Bash(git push * +*)",
      "Bash(git -* push *--force*)",
      "Bash(git -* push -f*)",
      "Bash(git -* push * -f*)",
      "Bash(git -* push * +*)",
      "Bash(git *--no-verify*)",
      "Bash(git reset --hard*)",
      "Bash(git -* reset --hard*)",
      "Bash(git clean*)",
      "Bash(git -* clean*)",
      "Bash(git stash)",
      "Bash(git stash -*)",
      "Bash(git stash push*)",
      "Bash(git stash save*)",
      "Bash(git stash pop*)",
      "Bash(git stash apply*)",
      "Bash(git stash drop*)",
      "Bash(git stash clear*)",
      "Bash(git -* stash)",
      "Bash(git -* stash -*)",
      "Bash(git -* stash push*)",
      "Bash(git -* stash save*)",
      "Bash(git -* stash pop*)",
      "Bash(git -* stash apply*)",
      "Bash(git -* stash drop*)",
      "Bash(git -* stash clear*)",
      "Bash(pkill *)",
      "Bash(killall *)"
    ]
  }
}
```
