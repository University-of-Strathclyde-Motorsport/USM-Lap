"""Decoupled suspension with a pushrod attached to the wishbone."""

from typing import Literal

from usmlap.kinematics.geometry.geometry_interface import SuspensionGeometry
from usmlap.kinematics.plot.geometry import SuspensionLines, SuspensionLineType
from usmlap.kinematics.points.link import (
    AcrossLink,
    SideLink,
    SuspensionMember,
    VirtualLink,
)
from usmlap.kinematics.points.point import Asymmetric, Symmetric


class DecoupledPushrodOnWishbone(SuspensionGeometry):
    """Decoupled suspension with a pushrod attached to the wishbone."""

    suspension_type: Literal["decoupled_pushrod_on_wishbone"]
    lower_inboard_fore: Symmetric
    lower_inboard_aft: Symmetric
    lower_outboard: Symmetric
    upper_inboard_fore: Symmetric
    upper_inboard_aft: Symmetric
    upper_outboard: Symmetric
    trackrod_inboard: Symmetric
    trackrod_outboard: Symmetric
    pushrod_outboard: Symmetric
    pushrod_rocker: Symmetric
    wheel_centre: Symmetric
    contact_patch_centre: Symmetric
    rocker_pivot: Symmetric
    rocker_axis: Symmetric
    heave_unit: Symmetric
    roll_unit: Asymmetric
    # heave_spring: Spring
    # roll_spring: Spring

    # Members

    @property
    def lower_wishbone_fore(self) -> SuspensionMember:
        return SuspensionMember(
            SideLink(self.lower_inboard_fore, self.lower_outboard)
        )

    @property
    def lower_wishbone_aft(self) -> SuspensionMember:
        return SuspensionMember(
            SideLink(self.lower_inboard_aft, self.lower_outboard)
        )

    @property
    def upper_wishbone_fore(self) -> SuspensionMember:
        return SuspensionMember(
            SideLink(self.upper_inboard_fore, self.upper_outboard)
        )

    @property
    def upper_wishbone_aft(self) -> SuspensionMember:
        return SuspensionMember(
            SideLink(self.upper_inboard_aft, self.upper_outboard)
        )

    @property
    def trackrod(self) -> SuspensionMember:
        return SuspensionMember(
            SideLink(self.trackrod_inboard, self.trackrod_outboard)
        )

    @property
    def pushrod(self) -> SuspensionMember:
        return SuspensionMember(
            SideLink(self.pushrod_rocker, self.pushrod_outboard)
        )

    # Virtual links

    @property
    def kingpin(self) -> VirtualLink:
        return VirtualLink(SideLink(self.lower_outboard, self.upper_outboard))

    @property
    def wheel_radius(self) -> VirtualLink:
        return VirtualLink(
            SideLink(self.wheel_centre, self.contact_patch_centre)
        )

    @property
    def track(self) -> AcrossLink:
        return AcrossLink(self.contact_patch_centre)

    # Shocks

    # @property
    # def heave_shock(self) -> Shock:
    #     return Shock(AcrossLink(self.heave_unit), spring=self.heave_spring)

    # @property
    # def roll_shock(self) -> Shock:
    #     return Shock(AcrossLink(self.roll_unit), spring=self.roll_spring)

    # Metrics

    def get_suspension_lines(self) -> SuspensionLines:
        return {
            SuspensionLineType.WISHBONE: [
                SideLink(self.lower_inboard_fore, self.lower_outboard),
                SideLink(self.lower_inboard_aft, self.lower_outboard),
                SideLink(self.upper_inboard_fore, self.upper_outboard),
                SideLink(self.upper_inboard_aft, self.upper_outboard),
            ],
            SuspensionLineType.PUSHROD: [
                SideLink(self.pushrod_rocker, self.pushrod_outboard)
            ],
            SuspensionLineType.TRACKROD: [
                SideLink(self.trackrod_inboard, self.trackrod_outboard)
            ],
            SuspensionLineType.UPRIGHT: [
                SideLink(self.lower_outboard, self.upper_outboard)
            ],
            SuspensionLineType.WHEEL_RADIUS: [
                SideLink(self.wheel_centre, self.contact_patch_centre)
            ],
            SuspensionLineType.ROCKER: [
                SideLink(self.rocker_pivot, self.pushrod_rocker)
            ],
            SuspensionLineType.HEAVE_UNIT: [AcrossLink(self.heave_unit)],
            SuspensionLineType.ROLL_UNIT: [AcrossLink(self.roll_unit)],
        }
