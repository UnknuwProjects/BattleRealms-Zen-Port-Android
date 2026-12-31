# Changelog

[Bahasa Indonesia](CHANGELOG.id.md) · [English](CHANGELOG.md) · [Deutsch](CHANGELOG.de.md) · [Français](CHANGELOG.fr.md) · [Русский](CHANGELOG.ru.md) · [Español](CHANGELOG.es.md) · [Polski](CHANGELOG.pl.md) · [Italiano](CHANGELOG.it.md) · [Tiếng Việt](CHANGELOG.vi.md) · [ไทย](CHANGELOG.th.md) · [Filipino](CHANGELOG.fil.md) · [Português](CHANGELOG.pt.md) · [Čeština](CHANGELOG.cs.md)

## 1.0.9

- "Báo lỗi" giờ kèm theo ảnh chụp màn hình game trong nhật ký, giúp thấy và sửa lỗi hiển thị dễ hơn. Ảnh chỉ đi cùng nhật ký và không bao giờ lưu vào thư viện của bạn.
- Sửa báo cáo crash giả: thoát game bình thường, khởi động lại, hay mở rồi đóng launcher không còn bị tính là crash. Gửi nhật ký tự động giờ chỉ xảy ra sau khi game thật sự bị văng.

## 1.0.8

- Spawn ngẫu nhiên mới trong bảng Hệ thống: điểm bắt đầu bị ẩn và vị trí được xáo trộn khi trận đấu bắt đầu. Đồng minh ở gần nhau, và trong multiplayer chủ phòng điều khiển còn khách tự động theo.
- Vị trí bắt đầu trong multiplayer giờ đồng bộ cho mọi người, kể cả người chơi vào phòng thủ công. Điểm spawn, màu người chơi và đội khớp trên mọi thiết bị, kèm chỉ báo đồng bộ trong sảnh.
- Tìm phòng đã sửa: phòng trên Server SEA lại được tìm thấy đáng tin cậy, và lời mời kết bạn hiển thị huy hiệu đỏ trên bong bóng chat cho đến khi bạn chấp nhận hoặc từ chối.
- Báo lỗi giờ có thể gửi log thẳng cho nhà phát triển kèm ghi chú ngắn. Gửi tự động sau khi crash là tùy chọn và mặc định tắt, còn chia sẻ file log vẫn lưu một zip chứa log hiện tại và log trước trong Download.

## 1.0.7

- Trình chỉnh Điều chỉnh mới trong Công cụ: tầm, sát thương, HP, tốc độ và chi phí của 140 quân và nhà, tới 10x, kèm giá trị gốc và kết quả, tìm kiếm, lọc clan và hồ sơ có tên. Chỉ chơi đơn.
- Chơi mạng luôn dùng chỉ số mặc định. Vào chơi mạng khi Điều chỉnh đang bật sẽ khởi động lại một lần kèm giải thích rõ ràng; hồ sơ của bạn hoạt động lại sau khi đóng và mở lại ứng dụng.
- Tải nhanh hơn: mỗi biến thể chỉ số có bộ nhớ đệm riêng, chuyển giữa mặc định, Balance và Điều chỉnh không còn dựng lại mọi thứ.
- Danh sách bạn bè đã sửa: cuộn không còn tự nhảy lên, và bạn bè đổi ảnh hồ sơ không còn hiện hai lần.
- Chọn quân bằng chạm đúp an toàn hơn khi dân số cao, và mọi màn hình giờ theo hướng của trình khởi chạy.

## 1.0.6

- «Xem AI đấu AI» đã hoàn thiện. Cách hoạt động: bật «Xem AI đấu AI» trong bảng Hệ thống trước trận Skirmish, chọn AI cho ô 1 như các ô khác, rồi bắt đầu trận. Sương mù tự mở và bạn chỉ việc xem; camera, bản đồ và Stats vẫn dùng được. Thưởng Insane và Very Hard tắt để trận đấu công bằng.
- Thẻ Stats AI mới: chạm biểu tượng Stats để xem trực tiếp gạo, nước, quân và nhà, cùng toàn bộ 14 thống kê trận đấu của mọi AI. AI đã thua bị gạch ngang, AI được chọn nổi bật hơn, và menu tạm dừng nằm trong thẻ. Trận đấu vẫn tiếp tục khi thẻ đang mở.
- Thông báo giờ có cho mọi AI, kèm tên AI và màu ô. Dòng mặc định không tên đã được ẩn.
- Bản đồ khán giả hình vuông như bản gốc: kéo, đổi kích thước, ẩn, và chạm để di chuyển camera. HUD dưới vẫn ẩn khi xem; đồng hồ FPS vẫn hiện.
- Camera Mixed đã sửa: chụm để zoom phẳng, vuốt hai ngón lên để nghiêng 3D, vuốt xuống để về bình thường. Chế độ camera giờ là 3D, Normal và Mixed.
- Chữ trong bảng điều khiển và trình khởi chạy đã gọn gàng ở cả 13 ngôn ngữ. Server SEA giờ hiện số người chơi đang kết nối.

## 1.0.5

- Tải từ Steam đã sửa: manifest tháng 9 đúng giờ được kiểm tra đầu tiên, và thông báo lỗi nói thật khi không tìm thấy phiên bản tương thích trên Steam thay vì khẳng định tải xuống thất bại.
- Sửa lỗi sảnh nhiều người chơi bị đơ vài giây sau khi vào phòng; các điểm xuất phát vẫn hiển thị trong lúc tải.
- Nhãn menu và bảng điều khiển giờ tự xuống dòng thay vì bị cắt, kể cả thanh trượt cheat.
- Công tắc mới “Xem AI đấu AI” trong bảng Hệ thống: ở Skirmish, ô 1 có thể giao cho AI và bạn chỉ xem. Bonus tài nguyên Insane/Very Hard tắt khi xem, để trận đấu công bằng.

## 1.0.4

- Download from Steam (Experimental): thêm các manifest ứng viên tháng 9–10 để chủ game tải bản tương thích. Mỗi ứng viên được kiểm tra đúng kích thước và hash exe trước khi tải đầy đủ.

## 1.0.3

- Starting Point Selection: chạm các điểm trên bản xem trước bản đồ để chọn điểm xuất phát cho bạn, đồng minh, AI và ô nhiều người chơi. Màu điểm theo màu người chơi và đội đã chọn, Đồng minh gần đặt đồng minh ở điểm gần nhất.
- Cuộn danh sách bản đồ, menu và dropdown bằng cách kéo chữ — thanh cuộn và mũi tên vẫn dùng được.
- Công tắc Balance trong Công cụ > Mod: chạm hàng để xem mọi thay đổi đơn vị, viên thuốc để bật/tắt (cần khởi động lại).
- Màu sảnh cho thấy phòng bạn bè, vào được, gần đầy và đầy ngay lập tức.
- Download from Steam (Experimental) nay kiểm tra manifest cũ tìm bản tương thích trước khi tải, lỗi Steam nằm trong log báo lỗi.
- Quản lý Mod mở thẳng menu mod, carousel có 15 ảnh chụp, log nay là logs/battlerealms.log.

## 1.0.2

- Tải từ Steam (Experimental): đăng nhập bằng tài khoản Steam của bạn (QR hoặc mật khẩu + Steam Guard) để tải bản game của chính bạn, có tiến trình, hủy/tiếp tục và xác minh phiên bản. Mật khẩu không bao giờ được lưu hay gửi tới máy chủ của chúng tôi; ghi nhớ tài khoản chỉ lưu token đã mã hóa trên thiết bị.
- Chat toàn cục và bạn bè: chạm vào tin nhắn để dịch sang ngôn ngữ launcher, và đặt cỡ chữ chat (Nhỏ / Thường / Lớn).
- Hồ sơ: chọn Clan và đồng bộ với avatar cùng danh sách online; đổi Clan không còn thay ảnh hồ sơ tùy chỉnh nữa.
- Bong bóng trả lời giờ vừa ngăn chat và cửa sổ tự do, không bị cắt.
- Server SEA bật mặc định khi cài mới; nếu trước đó bạn đã tắt, nó vẫn tắt.
- Hộp thoại cập nhật giờ hiện Điểm mới bằng ngôn ngữ của bạn, kèm liên kết Nhật ký thay đổi đầy đủ.

## 1.0.1

- Đã sửa chọn thư mục trên Android 10: thư mục lưu trữ hiện lại, và save/log ghi được vào thư mục game.

## 1.0.0

- Bản phát hành công khai đầu tiên cho Android 7 trở lên. Mang thư mục Battle Realms: Zen Edition của chính bạn — không kèm file game. Chọn thư mục thủ công, cộng phát hiện trong bộ nhớ trong và Download.
- Chiến dịch, skirmish và nhiều người chơi, gồm độ khó AI Very Hard và Insane.
- Chơi online trên Server SEA, với chế độ LAN và Server SEA + LAN, mời bạn vào phòng và trạng thái số người trong phòng.
- Chat toàn cục và DM bạn bè: văn bản, hình ảnh, tin nhắn thoại, emoji, trả lời, nhắc tên, cảm xúc, báo cáo và chặn.
- Hồ sơ người chơi: biệt danh, avatar clan hoặc ảnh tùy chỉnh, tiểu sử, trạng thái hiện diện, danh sách online và trạng thái trận trực tiếp kèm thời gian.
- Điều khiển cảm ứng và phím tắt tùy chỉnh, con trỏ trackpad cuộn đúng mép màn hình, chạy một chạm và nút HP/UI.
- Launcher và bảng trong game: cài đặt đồ họa, tỉ lệ render, bảng màu, đồng hồ và biểu đồ FPS, ping và chỉ báo pin.
- Lựa chọn renderer (ANGLE trên Vulkan, Mesa Zink, GLES hệ thống Android) và tải driver GPU tùy chọn phù hợp thiết bị.
- 13 ngôn ngữ, intro nguồn chính thức và vào thẳng game.
- Quản lý mod để nhập mod và bản đồ, tạm dừng offline từ bảng/chat và log báo lỗi.
- Cheat chơi đơn tùy chọn sau thỏa thuận mỗi phiên; khóa trong nhiều người chơi.
