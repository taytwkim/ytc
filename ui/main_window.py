from dataclasses import dataclass
from datetime import date

from PySide6.QtCore import QRectF, Qt, QUrl
from PySide6.QtGui import QPainter, QPainterPath, QPixmap
from PySide6.QtNetwork import QNetworkAccessManager, QNetworkReply, QNetworkRequest
from PySide6.QtWidgets import (
    QFrame,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QMainWindow,
    QPushButton,
    QScrollArea,
    QVBoxLayout,
    QWidget,
)

@dataclass(frozen=True)
class SearchResult:
    id: str
    title: str
    channel_name: str
    channel_id: str | None
    thumbnail_url: str | None
    seconds: int | None
    uploaded: date | None = None
    short: bool = False
    kind: str = "video"
    date_approximate: bool = False
    handle: str | None = None
    subscribers: int | None = None
    description: str | None = None

results = [
    SearchResult(
        id="UCMki_UkHb4qSc0qyEcOHHJw",
        kind="channel",
        title="NewJeans",
        channel_name="NewJeans",
        channel_id="UCMki_UkHb4qSc0qyEcOHHJw",
        thumbnail_url=(
            "https://yt3.ggpht.com/"
            "seIPyT29v_T3KcqQ1aHoAC8qHBVH4Pz4pPa1qpZL623ypce3of75-uA5US-TZyk5WwZLUO0n3A"
            "=s176-c-k-c0x00ffffff-no-rj-mo"
        ),
        seconds=None,
        handle="@NewJeans_official",
        subscribers=8_740_000,
        description="NewJeans Official YouTube NewJeans 공식 유튜브 채널.",
    ),
    SearchResult(
        id="CHp0Kaidr14",
        title=(
            "[뮤뱅 원테이크 4K] 뉴진스(NewJeans) 'Attention' 4K Bonus Ver. "
            "@뮤직뱅크(Music Bank) 220805"
        ),
        channel_name="KBS Kpop",
        channel_id="UCeLPm9yH_a_QH8n6445G-Ow",
        thumbnail_url=(
            "https://i.ytimg.com/vi/CHp0Kaidr14/hq720.jpg"
            "?sqp=-oaymwEcCNAFEJQDSFXyq4qpAw4IARUAAIhCGAFwAcABBg=="
            "&rs=AOn4CLBnA9hLRp-MpBit6C8ugIek1X-_3g"
        ),
        seconds=197,
        uploaded=date(2022, 11, 30),
        date_approximate=True,
    ),
    SearchResult(
        id="ZncbtRo7RXs",
        title="NewJeans (뉴진스) ‘Supernatural’ Official MV (Part.1)",
        channel_name="HYBE LABELS",
        channel_id="UC3IZKseVpdzPSBaWxBxundA",
        thumbnail_url=(
            "https://i.ytimg.com/vi/ZncbtRo7RXs/hq720.jpg"
            "?sqp=-oaymwEcCNAFEJQDSFXyq4qpAw4IARUAAIhCGAFwAcABBg=="
            "&rs=AOn4CLB8KBJM5HXMkJspwKh50YcoaX1ATw"
        ),
        seconds=191,
        uploaded=date(2024, 11, 30),
        date_approximate=True,
    ),
    SearchResult(
        id="FLVLttypmY0",
        title="[뉴진스 전멤버 다니엘 진짜X됐다]#뉴진스 #다니엘 #민희진",
        channel_name="답답해",
        channel_id="UC9i4QGlNtVRRaswCOxRpxgA",
        thumbnail_url=(
            "https://i.ytimg.com/vi/FLVLttypmY0/hq720.jpg"
            "?sqp=-oaymwEcCNAFEJQDSFXyq4qpAw4IARUAAIhCGAFwAcABBg=="
            "&rs=AOn4CLBtmnF5UWWeZCfQfpvon6HnBqKK1w"
        ),
        seconds=317,
        uploaded=date(2026, 11, 29),
        date_approximate=True,
    ),
    SearchResult(
        id="SP-LJqVgQuw",
        title="NewJeans interview",
        channel_name="침착맨",
        channel_id="UCUj6rrhMTR9pipbAWBAMvUQ",
        thumbnail_url=(
            "https://i.ytimg.com/vi/SP-LJqVgQuw/hq720.jpg"
            "?sqp=-oaymwEcCNAFEJQDSFXyq4qpAw4IARUAAIhCGAFwAcABBg=="
            "&rs=AOn4CLD6bzNkXyTDCniQd66BlJVTCo7rJA"
        ),
        seconds=2922,
        uploaded=date(2023, 11, 30),
        date_approximate=True,
    ),
]

class MainWindow(QMainWindow):
    def __init__(self, app):
        super().__init__()

        self.app = app
        self.setWindowTitle("ytc")

        content = QWidget()
        layout = QVBoxLayout(content)

        search_bar = SearchBar()
        layout.addWidget(search_bar)

        results_content = QWidget()
        results_layout = QVBoxLayout(results_content)

        self.thumbnail_loader = QNetworkAccessManager(self)

        for index, result in enumerate(results):
            if index > 0:
                separator = QFrame()
                separator.setFixedHeight(1)
                separator.setStyleSheet("background-color: palette(mid);")
                results_layout.addWidget(separator)

            if result.kind == "channel":
                row = ChannelResultRow(result, self.thumbnail_loader)
            else:
                row = VideoResultRow(result, self.thumbnail_loader)

            results_layout.addWidget(row)

        # Add flexible empty space after the last result.
        results_layout.addStretch()

        results_area = QScrollArea()
        results_area.setFrameShape(QFrame.Shape.NoFrame)
        results_area.setWidgetResizable(True)
        results_area.setWidget(results_content)
        
        layout.addWidget(results_area, 1)

        self.setCentralWidget(content)


class SearchBar(QWidget):
    def __init__(self):
        super().__init__()

        layout = QHBoxLayout(self)

        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("Search video or channel")
        self.search_input.returnPressed.connect(self.submit_search)
        layout.addWidget(self.search_input)
    
        self.search_button = QPushButton("Search")
        self.search_button.clicked.connect(self.submit_search)
        layout.addWidget(self.search_button)
    

    def submit_search(self):
        print(self.search_input.text())


class VideoResultRow(QWidget):
    def __init__(self, result: SearchResult, thumbnail_loader: QNetworkAccessManager):
        super().__init__()

        row_layout = QHBoxLayout(self)
        row_layout.setSpacing(24)

        thumbnail = QLabel("Thumbnail")
        thumbnail.setFixedSize(160, 90)
        thumbnail.setAlignment(Qt.AlignmentFlag.AlignCenter)
        row_layout.addWidget(thumbnail)
        load_thumbnail(thumbnail, result.thumbnail_url, thumbnail_loader)

        info_layout = QVBoxLayout()
        info_layout.setSpacing(4)
        info_layout.setAlignment(Qt.AlignmentFlag.AlignVCenter)
        row_layout.addLayout(info_layout, 1)

        title = QLabel(result.title)
        title.setWordWrap(True)
        title_font = title.font()
        title_font.setBold(True)
        title.setFont(title_font)
        info_layout.addWidget(title)
        info_layout.addSpacing(4)

        channel_name = QLabel(result.channel_name)
        metadata_font = channel_name.font()
        metadata_font.setPointSize(metadata_font.pointSize() - 2)
        channel_name.setFont(metadata_font)
        info_layout.addWidget(channel_name)

        if result.uploaded is not None:
            uploaded = result.uploaded.strftime("%b %d, %Y")
            if result.date_approximate:
                uploaded = f"Approx. {uploaded}"
            upload_date = QLabel(uploaded)
            upload_date.setFont(metadata_font)
            info_layout.addWidget(upload_date)


class ChannelResultRow(QWidget):
    def __init__(self, result: SearchResult, thumbnail_loader: QNetworkAccessManager):
        super().__init__()

        row_layout = QHBoxLayout(self)
        row_layout.setSpacing(24)

        thumbnail = QLabel("Channel image")
        thumbnail.setFixedSize(160, 90)
        thumbnail.setAlignment(Qt.AlignmentFlag.AlignCenter)
        row_layout.addWidget(thumbnail)
        load_thumbnail(thumbnail, result.thumbnail_url, thumbnail_loader, rounded=True)

        title = QLabel(result.title)
        title.setWordWrap(True)
        title_font = title.font()
        title_font.setBold(True)
        title.setFont(title_font)
        row_layout.addWidget(title, 1)


def load_thumbnail(label, url, thumbnail_loader, rounded=False):
    if not url:
        return

    request = QNetworkRequest(QUrl(url))
    reply = thumbnail_loader.get(request)

    def show_thumbnail():
        reply.deleteLater()
        if reply.error() != QNetworkReply.NetworkError.NoError:
            return

        image = QPixmap()
        if not image.loadFromData(reply.readAll()):
            return

        if rounded:
            image = crop_thumbnail(image, label.height())
        else:
            image = image.scaled(
                label.size(),
                Qt.AspectRatioMode.KeepAspectRatio,
                Qt.TransformationMode.SmoothTransformation,
            )

        label.setPixmap(image)

    reply.finished.connect(show_thumbnail)
    label.destroyed.connect(reply.abort)

# Use round thumbnails for channels
def crop_thumbnail(image, diameter):
    image = image.scaled(
        diameter, diameter,
        Qt.AspectRatioMode.KeepAspectRatioByExpanding,
        Qt.TransformationMode.SmoothTransformation,
    )

    rounded = QPixmap(diameter, diameter)
    rounded.fill(Qt.GlobalColor.transparent)

    circle = QPainterPath()
    circle.addEllipse(QRectF(0, 0, diameter, diameter))

    painter = QPainter(rounded)
    painter.setRenderHint(QPainter.RenderHint.Antialiasing)
    painter.setClipPath(circle)

    x = (diameter - image.width()) // 2
    y = (diameter - image.height()) // 2
    painter.drawPixmap(x, y, image)
    painter.end()

    return rounded
