# 007 — Mapping Extensions: showing the related item's title and thumbnail on a map cluster

| | |
|---|---|
| **Status** | Resolved (custom code, demo site) |
| **Installation(s)** | Omeka-S Workspace Demo 1 (site: *Friendship in Fiction Across the Atlantic*) |
| **Type** | Limitation / fix |
| **Raised by** | |
| **Date raised** | 2026-12-10 |
| **Modules involved** | [Mapping Extensions](https://github.com/Systemik-Solutions/OmekaS-MappingExtensions) (Systemik Solutions) |
| **GitHub Issues** | |

## Summary

In Mapping Extensions' **Map linked items instead** mode, the linked items cluster at the location of the item they relate to, but the cluster popup doesn't show that item. You get a plain list of the linked items, with no indication of what they belong to. We changed two module files so each cluster popup shows the related item's **title and thumbnail** as a linked heading, with its linked items listed underneath. The change is in [`scripts/007-mapping-extensions-cluster-title-thumbnail.patch`](../scripts/007-mapping-extensions-cluster-title-thumbnail.patch). It's custom code, so a module update will overwrite it.

## Context

**Map linked items instead** lets items without a location of their own appear on a map, placed at the location of an item they link to. Our example: a person record has a location, and several book records link to that person. With this mode on, the books appear on the map at the person's location.

The problem is that the item with the location (the person) is never drawn, only its linked items are. Clicking the cluster shows "N places in this cluster" and a list of the linked items, so a visitor can't tell whose cluster it is.

Tested on Mapping Extensions 1.1.3 (GitHub `main`, commit `5aa5cb1`, 2026-12-09) with Omeka S 4.2.1.

## Findings

### What the module does by default

- In linked-items mode, the server (`getFeaturesActionForLinkedItems` in `src/Controller/Site/IndexController.php`) returns one marker per linked item, placed at the related item's coordinates. The related item itself is skipped.
- The cluster popup (`clusterclick` in `asset/js/MappingModule.js`) lists each marker's title. It has no information about which item the markers belong to.
- Without the code change, the only way to get the related item into its own cluster is to give it a property that links to itself and include that property under **Linked Items → Property**. This works, but it puts an odd self-link in the public metadata, and the popup still has no heading.

### What we changed

Every change is marked with a `// CUSTOM` comment.

**`src/Controller/Site/IndexController.php`**
- Includes the related item itself in its cluster.
- Tags every marker with the related item's ID, title, URL and thumbnail (`origin_id`, `origin_title`, `origin_url`, `origin_thumb`, `is_origin`).
- **Thumbnail source:** the related item's own thumbnail. If it has none, the thumbnail of the first item linked in its `schema:associatedMedia` property is used instead. In our data, that property links a record to a separate image item. Change the property name in the code if your data stores images differently.
- Skips repeat entries when an item has duplicate locations at the same coordinates. Without this, linked items were listed twice.

**`asset/js/MappingModule.js`**
- When markers carry these tags, the cluster popup is grouped by related item. Each group shows a thumbnail (48 px) and the related item's title as a link to its page, then a count, then the linked items. The related item isn't repeated in its own list.
- If several related items fall in one cluster (common when zoomed out), each gets its own section.
- The whole popup scrolls (`maxHeight: 320`). Before this, large clusters were cut off at the bottom of the map.
- Clusters without the tags, such as the admin maps, keep the module's original popup.

Not changed: the sidebar view (**Show tabs in place sidebar**) and the timeline.

### Block settings used

On a *Map by query* block: **Map linked items instead** on, and **Linked Items → Property** set to the property the linked items use to point at the related item (`schema:creator` in our data). Leaving the property empty matches links through any property, which can pull in unrelated items.

### Applying the patch

With command-line access, from the Omeka root:

```bash
cd modules/MappingExtensions
cp src/Controller/Site/IndexController.php src/Controller/Site/IndexController.php.bak
cp asset/js/MappingModule.js asset/js/MappingModule.js.bak
git apply --check /path/to/007-mapping-extensions-cluster-title-thumbnail.patch   # dry run
git apply /path/to/007-mapping-extensions-cluster-title-thumbnail.patch
```

Without command-line access (for example cPanel), apply the patch to a local copy of the same module version, then upload the two changed files over the originals.

Hard-refresh the browser afterwards (Cmd/Ctrl+Shift+R). To roll back, restore the `.bak` files.

If the dry run fails after a module update, the upstream code has changed. Use the patch as a guide to re-add the `// CUSTOM` blocks by hand.

### Other things noticed along the way

- Adding a location in the item edit form sometimes saved it twice. The duplicate showed on the item's view screen but not in the edit form, so it couldn't be deleted there. We removed the duplicates from the `mapping_feature` table in phpMyAdmin.
- The GitHub zip unzips as `OmekaS-MappingExtensions-main`. The folder must be renamed to `MappingExtensions`, or Omeka can't find the module.

## Options

| Option | Pros | Cons | Needs new module? |
|--------|------|------|-------------------|
| Self-link on each related item (no code) | Survives module updates | Odd metadata on public pages; no heading or thumbnail in the popup | No |
| **Patch the module (chosen)** | Title and thumbnail shown per cluster; linked items grouped underneath | Must be re-applied after every module update | No |
| Ask Systemik Solutions for an "include related item" option | Would make the patch unnecessary | Not in our control | No |

## Decision

Patched the module on the demo site, 2026-12-10.

## Next steps

- [ ] Suggest the feature to Systemik Solutions on the [Mapping Extensions repo](https://github.com/Systemik-Solutions/OmekaS-MappingExtensions), and report the duplicate-location save.
- [ ] Re-check the patch after any Mapping Extensions update.

## Log

- 2026-12-10 — Issue found and fixed on the demo site. Code changes developed with an AI assistant (Claude), checked against the module source, and tested on the demo site.
- 2026-12-16 — Doc created. Patch confirmed to apply cleanly to the current `main` (commit `5aa5cb1`).
