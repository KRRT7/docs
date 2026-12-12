---
title: LabVIEW Installation Directory Is Not Writable
---

# LabVIEW installation directory is not writable

## Symptoms

- When you install packages, uninstall packages, or apply a package configuration, VIPM stops and shows a dialog titled **VIPM - LabVIEW Folder Not Writable**. The dialog names a LabVIEW version and a folder.
- The results window that follows lists each package with the status **LabVIEW Folder Not Writable**.

Nothing is installed or changed when this happens.

## Cause

VIPM installs packages into the LabVIEW installation directory, in folders such as `vi.lib`, `user.lib`, `resource`, `menus`, and `project`. To do that, your user account needs permission to write to that directory.

VIPM checks this before it starts. If your user account cannot write to the directory, VIPM stops before it changes anything and shows the dialog.

Your user account may not have this permission when:

- LabVIEW was installed so that only administrators can change its installation directory.
- The directory is owned by another account. On Linux and macOS, it is owned by `root` unless that has been changed.
- An administrator has restricted the directory.

## Resolution

Make the LabVIEW installation directory writable for your user account, then try again.

Use the folder that the dialog names. Changing a directory's permissions usually needs administrator rights, so you may need an administrator to do this for you.

### Windows

In File Explorer:

1. Right-click the LabVIEW installation directory and choose **Properties**. By default the directory is `C:\Program Files\National Instruments\LabVIEW <version>`.
2. On the **Security** tab, click **Edit**. Windows asks for administrator approval.
3. Click **Add**, type your user account name, and click **OK**. To give this permission to every user of the computer, type `Authenticated Users` instead.
4. With the new entry selected, check **Allow** next to **Modify**.
5. Click **OK**. Windows applies the permission to all of the subfolders and files. If it asks whether to apply the change to subfolders and files, choose **Yes**.

Or, from the command line: open the Start menu, type `cmd`, and choose **Run as administrator**. Then run this command, with the folder that the dialog names. It does not work as written in PowerShell.

```
icacls "C:\Program Files\National Instruments\LabVIEW <version>" /grant "%USERDOMAIN%\%USERNAME%:(OI)(CI)M"
```

`%USERDOMAIN%\%USERNAME%` stands for the account that the Command Prompt is running as. If you had to enter another account's name and password to open the Command Prompt as administrator, type your own user account name in its place.

### Linux

Change the owner of the LabVIEW installation directory to your user account. Use the folder that the dialog names, for example:

```bash
sudo chown -R $USER "/usr/local/natinst/LabVIEW-<version>-64"
```

See the [Permissions Guide](../linux/permissions-guide.md) for the other folders that VIPM needs on Linux.

### macOS

Change the owner of the LabVIEW installation directory to your user account. Use the folder that the dialog names:

```bash
sudo chown -R $USER "<folder that the dialog names>"
```

See [File Permission Errors running VIPM on macOS](https://support.vipm.io/hc/en-us/articles/360055884411-File-Permission-Errors-running-VIPM-on-macOS) for more on macOS.

## Do not run VIPM as administrator instead

!!! warning

    Running VIPM as administrator (on Linux and macOS, with `sudo`) is not recommended as a way around this.

    While VIPM runs as administrator, files that it creates and maintains can become writable only by administrators. VIPM may then not work correctly when you later run it as a normal user.

Run VIPM as a normal user, with a LabVIEW installation directory that your user account can write to.

## Undoing the change

To remove the permission later:

- **Windows:** in the folder's **Properties**, on the **Security** tab, click **Edit**, select the entry that you added, and click **Remove**. Or, from an administrator Command Prompt, with the same account name that you used above:

    ```
    icacls "C:\Program Files\National Instruments\LabVIEW <version>" /remove:g "%USERDOMAIN%\%USERNAME%"
    ```

- **Linux and macOS:** change the owner back, for example `sudo chown -R root "<folder>"`.

## Related articles

- [Permissions Guide](../linux/permissions-guide.md) for VIPM on Linux
- [VIPM for Linux](https://support.vipm.io/hc/en-us/articles/214135743-VIPM-for-Linux)
- [File Permission Errors running VIPM on macOS](https://support.vipm.io/hc/en-us/articles/360055884411-File-Permission-Errors-running-VIPM-on-macOS)
- [NI knowledge article on this problem](https://knowledge.ni.com/KnowledgeArticleDetails?id=kA0VU000000F44v0AC&l=en-US)

--8<-- "need-help.md"
