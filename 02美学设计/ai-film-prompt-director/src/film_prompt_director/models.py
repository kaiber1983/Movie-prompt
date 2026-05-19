from __future__ import annotations

from enum import StrEnum
from pydantic import BaseModel, Field


class GenerationMode(StrEnum):
    I2V = "I2V"
    T2V = "T2V"


class OutputFormat(StrEnum):
    MARKDOWN = "markdown"
    JSON = "json"
    BOTH = "both"


class ProjectRequest(BaseModel):
    script: str
    duration: int = 60
    style: str = "电影写实，高审美，高质感"
    director_style: str = "cold_suspense"
    aspect_ratio: str = "16:9"
    mode: GenerationMode = GenerationMode.I2V
    shot_count: int | None = None
    remote_shot_json: bool = False
    max_rewrites: int = 0




class AgentSection(BaseModel):
    title: str
    content: str


class VisualAsset(BaseModel):
    asset_id: str
    asset_type: str
    name: str
    path: str
    prompt: str
    negative_prompt: str = ""


class ShotBenchScore(BaseModel):
    shot_size: int = 0
    shot_framing: int = 0
    camera_angle: int = 0
    lens_size: int = 0
    lighting_type: int = 0
    lighting_condition: int = 0
    composition: int = 0
    camera_movement: int = 0

    @property
    def average(self) -> float:
        values = [
            self.shot_size,
            self.shot_framing,
            self.camera_angle,
            self.lens_size,
            self.lighting_type,
            self.lighting_condition,
            self.composition,
            self.camera_movement,
        ]
        return round(sum(values) / len(values), 1)


class Shot(BaseModel):
    shot_id: str
    scene_id: str = "SC001"
    start: float
    end: float
    story_function: str
    shot_size: str
    shot_framing: str
    camera_movement: str
    camera_angle: str
    lens_size: str
    composition: str
    lighting_type: str
    lighting_condition: str
    lighting: str
    action: str
    emotion: str
    sound: str
    style: str
    references: list[str] = Field(default_factory=list)
    prompt: str = ""
    shotbench_score: ShotBenchScore = Field(default_factory=ShotBenchScore)
    quality_score: int = 0
    quality_notes: list[str] = Field(default_factory=list)


class SceneBreakdown(BaseModel):
    scene_id: str
    heading: str
    summary: str
    location: str
    characters: list[str] = Field(default_factory=list)
    props: list[str] = Field(default_factory=list)
    mood: str = ""
    duration: float = 0
    shot_count: int = 0


class ProjectPlan(BaseModel):
    request: ProjectRequest
    genre: str = ""
    scenes: list[SceneBreakdown] = Field(default_factory=list)
    sections: list[AgentSection] = Field(default_factory=list)
    assets: list[VisualAsset] = Field(default_factory=list)
    shots: list[Shot] = Field(default_factory=list)
