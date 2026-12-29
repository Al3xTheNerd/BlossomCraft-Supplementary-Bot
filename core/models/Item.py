from dataclasses import dataclass, field
from typing import Dict, List
import discord

from core.env import siteBaseURL
from core.models.Crate import Crate
from core.models.MiscGroup import MiscGroup


@dataclass
class Item:
    """Helper class to standardize Items"""
    id: int
    CrateID: int
    TagPrimary: str
    TagSecondary: str
    TagTertiary: str
    TagQuaternary: str
    TagQuinary: str
    TagSenary: str
    TagSeptenary: str
    WinPercentage: str
    RarityHuman: str
    ItemName: str
    Notes: str
    ItemHuman: str
    ImageType: str
    ConnectedItems: str
    Tags: List[str] = field(default_factory=list)


def _normalize_dynamic_tags(raw_tags) -> List[str]:
    if not raw_tags:
        return []
    if isinstance(raw_tags, list):
        result = []
        for entry in raw_tags:
            if isinstance(entry, dict):
                name = entry.get("name") or entry.get("TagName") or entry.get("label")
                if name:
                    result.append(str(name).strip())
            elif entry:
                result.append(str(entry).strip())
        return result
    if isinstance(raw_tags, str):
        return [t.strip() for t in raw_tags.split(",") if t.strip()]
    return []


def get_item_tags(item: Item, include_legacy_fallback: bool = True) -> List[str]:
    """Return dynamic tags first; optionally merge/fallback to legacy TagPrimary..Septenary."""
    dynamic = [t for t in (item.Tags or []) if t]
    if not include_legacy_fallback:
        return list(dict.fromkeys(dynamic))

    legacy = [
        t.strip()
        for t in [
            item.TagPrimary,
            item.TagSecondary,
            item.TagTertiary,
            item.TagQuaternary,
            item.TagQuinary,
            item.TagSenary,
            item.TagSeptenary,
        ]
        if t and t.strip()
    ]
    merged = dynamic + [t for t in legacy if t not in dynamic]
    return merged


def dictToItem(item: Dict[str, object]):
    raw_dynamic = item.get("Tags") if "Tags" in item else item.get("tags")
    return Item(
        int(item["id"]),
        int(item["CrateID"]),
        str(item.get("TagPrimary") or ""),
        str(item.get("TagSecondary") or ""),
        str(item.get("TagTertiary") or ""),
        str(item.get("TagQuaternary") or ""),
        str(item.get("TagQuinary") or ""),
        str(item.get("TagSenary") or ""),
        str(item.get("TagSeptenary") or ""),
        str(item.get("WinPercentage") or ""),
        str(item.get("RarityHuman") or ""),
        str(item.get("ItemName") or ""),
        str(item.get("Notes") or ""),
        str(item.get("ItemHuman") or ""),
        str(item.get("ImageType") or ""),
        str(item.get("ConnectedItems") or ""),
        Tags=_normalize_dynamic_tags(raw_dynamic),
    )


async def itemToEmbed(
        item: Item,
        crateList: List[Crate],
        timesSeen: int | None,
        groupList: List[MiscGroup] | None,
) -> discord.Embed:
    embed = discord.Embed(
        title=f"{item.ItemName}",
        url=f"{siteBaseURL}items/item/{item.id}",
        colour=0x00b0f4,
    )
    if item.CrateID:
        crateName = [x for x in crateList if item.CrateID == x.id][0].CrateName
        embed.add_field(name="Crate", value=f"{crateName}", inline=True)

    all_tags = get_item_tags(item, include_legacy_fallback=True)
    if item.Tags:
        embed.add_field(
            name="Tags",
            value=", ".join(all_tags[:25]) if all_tags else "None",
            inline=False,
        )
    else:
        for label, val in [
            ("Primary Tag", item.TagPrimary),
            ("Secondary Tag", item.TagSecondary),
            ("Tertiary Tag", item.TagTertiary),
            ("Quaternary Tag", item.TagQuaternary),
            ("Quinary Tag", item.TagQuinary),
            ("Senary Tag", item.TagSenary),
            ("Septenary Tag", item.TagSeptenary),
        ]:
            if val:
                embed.add_field(name=label, value=f"{val}", inline=True)

    if item.Notes:
        embed.add_field(name="Notes", value=f"{item.Notes}", inline=False)
    if item.ConnectedItems:
        if groupList:
            groupName = [x for x in groupList if int(item.ConnectedItems) == x.id][0].GroupName
            embed.add_field(
                name="Connected Items",
                value=f"`/search group group:{groupName}`",
                inline=False,
            )

    embed.set_image(url=f"{siteBaseURL}static/images/Descriptions/{item.id}.png")
    embed.set_thumbnail(url=f"{siteBaseURL}static/images/Icons/{item.id}.{item.ImageType}")
    if timesSeen:
        embed.set_footer(text=f"Times Searched: {timesSeen}")
    return embed
