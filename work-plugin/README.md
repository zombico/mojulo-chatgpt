# Mojulo 4.0 RC for ChatGPT Work

This branch stages a skills-only Work package for local evaluation. Its plugin ID is unchanged. Use an isolated test environment. The production branch, npm tags and optional HTTP bridge remain separate.

## Evaluate the candidate

Use the trusted `Mojulo-4.0.0-rc.3.f06b.1.zip` archive from [F06B](https://github.com/zombico/mojulo/tree/5551997ba1e06695fc2b4670eaec024ed29cc924/research/1228f/last-mile). Its SHA-256 is `276f8612f40afc4b1862ff2bf74d2c2627f1605686c32ef7cf045ec7e6d1f295`. Supply it separately. The launcher verifies it before extracting it. Use Node 24, npm, Python 3.12 and Linux x64 with glibc. Allow at least 1 GB free.

From the repository root with the archive in the current directory, run the following in Bash.

```sh
bash work-plugin/skills/mojulo/scripts/candidate.sh "$PWD" "$PWD/Mojulo-4.0.0-rc.3.f06b.1.zip"
bin="$PWD/.mojulo-rc/4.0.0-rc.3.f06b.1/bin"
"$bin/mojulo-work" --version
"$bin/mojulo-world" --version
"$bin/mojulo-work" orient
```

For reuse omit the ZIP argument. Preserve the version record and editable state under the versioned directory. The candidate bypasses the normal bootstrap for its entire lifetime. The ordinary bootstrap script and its tests remain available to maintainers. Never use them for a candidate session.

## Package and check

Package this directory with plugin.json, skills/ and assets/ at the ZIP root. Exclude the README, runtime, kit and project state. Use only one copy of the plugin in the test host.

Ask for a walkable courtyard with a lamp and steps. In another session move the lamp while keeping the steps visible. Verify the same ref and a changed export. Test the downloaded artifact and record the host, CLI and plugin versions. A local CLI check alone leaves host discovery, installation and handoff unverified.
