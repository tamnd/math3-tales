---
title: Nút bấc và chiếc đồng hồ bấm giờ
form: 2
quote: "Chỗ nào trên máng cũng có người thấy nút bấc. Đương sự khai rằng không hề dừng lại ở chỗ nào."
by: "Chiếc đồng hồ bấm giờ, ra làm chứng"
---

Bức thư có hai trang. Trang đầu, bác thợ đóng bánh xe hỏi thăm bà thợ xay, hỏi thăm con la của bà, rồi hỏi thăm món bánh bà cho bác mùa đông năm ngoái. Trang sau chỉ có một câu hỏi. Bánh xe nước cũ ở cối xay đã gãy tan, bác đang đóng bánh mới, mà bánh xe nào cũng chỉ đóng cho một tốc độ. *Đúng vào khoảnh khắc nước tới bánh xe thì nước chảy nhanh bao nhiêu? Xin đừng gửi số trung bình. Tôi cưa gỗ rồi đấy.*

Bà thợ xay người to lớn, lông mày lúc nào cũng dính bột. Bà đọc to bức thư cho ba vị khách nghe, gồm cô bé Alice, cậu bé Oliver và Giáo sư Abel, rồi đưa bút cho Alice. Alice viết "Thưa bác, tốc độ là", rồi cô dừng lại, và mực khô dần. Trong một khoảnh khắc, một giọt nước chỉ ở một chỗ, chẳng đi đâu cả. Vậy làm sao mà nhanh được?

## Mười mét, một mét, một gang tay

Ít ra thì cũng đo được. Nước chảy xuống theo một cái máng thẳng ghép bằng ván, từ cửa nước đến chỗ đặt bánh xe dài mười mét. Bánh xe không còn, nên chẳng có gì chắn đường, và qua chỗ ấy máng vẫn chạy tiếp. Bà thợ xay kéo cửa nước lên, một nút bấc cưỡi lên dòng nước đầu tiên, còn Oliver cầm phấn chạy theo bên cạnh. Alice cầm đồng hồ bấm giờ, cứ tròn một giây lại hô, và nghe tiếng hô là cậu đánh dấu chỗ nút bấc. Đây là một vài dấu trong số đó.

| Giây | 0 | 1 | 2 | 3 | 5 | 9 | 10 | 11 | 12 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Mét | 0 | 0,1 | 0,4 | 0,9 | 2,5 | 8,1 | 10 | 12,1 | 14,4 |

![Hình 1. Cái máng và các dấu phấn của mười giây đầu. Nút bấc cần đúng mười giây để tới chỗ đặt bánh xe. Dấu của giây 1 và giây 2 không ghi tên vì nằm quá sát nhau.](figs/01-vi.svg)

Các dấu phấn đều theo một quy tắc: sau $t$ giây, nút bấc cách cửa nước $\frac{t^2}{10}$ mét. Ta coi như ở giữa các dấu, quy tắc ấy vẫn đúng. Gọi quãng đường là $f(t)$, vậy $f(t)=\frac{t^2}{10}$, và $f(10)=10$ là chỗ đặt bánh xe.

**Tốc độ trung bình** là quãng đường chia cho thời gian đi hết quãng ấy. Cả cái máng thì mười mét trong mười giây, tức $1$ mét trên giây. Nhưng mấy giây đầu nút bấc chỉ nhích từng chút, đến cuối thì Oliver phải chạy. Con số này vì thế quá nhỏ so với đoạn cuối, mà bánh xe lại đặt ở cuối. Tốt hơn là chỉ lấy giây cuối cùng, hoặc một phần mười giây cuối, hoặc một phần trăm. Không ngón tay nào bấm nhanh đến thế, nhưng đã có quy tắc $f(t)=\frac{t^2}{10}$ để tính.

| Thời gian | Quãng trước bánh xe | Trung bình | Quãng sau bánh xe | Trung bình |
|---|---:|---:|---:|---:|
| 1 giây | 1,9 m | 1,9 | 2,1 m | 2,1 |
| 1 phần mười | 0,199 m | 1,99 | 0,201 m | 2,01 |
| 1 phần trăm | 0,01999 m | 1,999 | 0,02001 m | 2,001 |

![Hình 2. Đường nằm ngang ứng với 2 mét trên giây. Tốc độ trung bình trước bánh xe tăng dần tới đường ấy, tốc độ trung bình sau bánh xe giảm dần về đường ấy. Độ cao không vẽ đúng tỉ lệ.](figs/02-vi.svg)

Bây giờ thì nhìn ra được rồi. Từ hai phía, các tốc độ trung bình tiến dần tới cùng một con số, và con số ấy là $2$. Ta gọi đó là tốc độ của nút bấc *tại thời điểm* $10$. Sách vật lý gọi là vận tốc tức thời.

## Khoảng thời gian ngắn nhất

Oliver nảy ra một ý để khỏi phải tính phần còn lại của bảng. Thời gian ngắn đã tốt, ngắn hơn lại càng tốt, thế thì tốt nhất là không mất chút thời gian nào. Cậu bấm hai nút đồng hồ cùng một lúc. Quãng đường: không. Thời gian: không. Cậu lấy số nọ chia cho số kia, rồi báo cáo rằng nút bấc đứng yên.

::: {.verse}
**Ngón tay nhanh nhất**

| Bấm cho chạy, bấm cho dừng,
| Nút trôi một giọt, xem chừng vẫn lâu.
| Bấm hai nút sát bên nhau,
| Chẳng còn kẽ hở trước sau, lạ kỳ!
| Không đường, không phút trôi đi,
| Hỏi rằng nhanh chậm, lấy gì mà hay?
:::

Nhưng $\frac00$ không phải là $0$. Phân số $\frac wz$ hỏi: số nào nhân với $z$ thì được $w$? Với $\frac00$ thì $0$ cũng được, $2$ cũng được, mười bảy cũng được, vì số nào nhân với $0$ cũng bằng $0$. Ở đúng khoảnh khắc ấy, phép chia không trả lời.

Đã không được đứng ở đúng khoảnh khắc ấy thì ta lại gần, muốn gần bao nhiêu cũng được. Cho $h$ là một khoảng thời gian khác $0$. Nếu $h$ dương, ta nhìn quãng thời gian sau thời điểm $10$. Nếu $h$ âm, ta nhìn quãng thời gian trước đó. Tốc độ trung bình từ $10$ đến $10+h$ là

$$\frac{f(10+h)-f(10)}h=\frac{\frac{(10+h)^2}{10}-10}h=\frac{2h+\frac{h^2}{10}}h=2+\frac h{10}.$$

Ở bước cuối ta đã chia cho $h$, nên $h$ không được bằng $0$. Giờ thì cả cái bảng nằm gọn trong một biểu thức ngắn. Không $h$ nào cho đúng số $2$, vì lúc nào cũng còn dư $\frac h{10}$. Nhưng phần dư ấy muốn nhỏ bao nhiêu cũng được. Bà thợ xay thử ngay. "Chỉ được lệch dưới một phần nghìn!" bà bảo. Alice đáp: cứ lấy chưa tới một phần trăm giây, trước hay sau đều được, thì $\frac h{10}$ nhỏ hơn một phần nghìn. "Dưới một phần triệu!" Thế thì lấy chưa tới một phần trăm nghìn giây. Bà đòi gần đến đâu, Alice cũng tìm được một khoảng thời gian vừa ý bà. Ở Chương 5, đó chính là ý nghĩa của **giới hạn**, và giới hạn ở đây là $2$.

Một tốc độ trung bình như vậy, lấy độ thay đổi của quãng đường chia cho độ thay đổi của thời gian, còn gọi là **tỉ sai phân**. Ta viết $h\to0$ khi $h$ tiến gần $0$ bao nhiêu cũng được mà không bằng $0$. Giới hạn của tỉ sai phân khi $h\to0$ là **đạo hàm** của $f$ tại $10$. Ta viết $f'(10)=2$, đọc là "f phẩy tại mười".

Hai bên, trước và sau, phải cùng cho một con số. Giả sử có người chắn một tấm ván ngay sau chỗ đặt bánh xe, đúng thời điểm $10$ thì nút bấc đụng ván và nằm lại đó. Khi ấy các tốc độ trung bình phía trước vẫn là $1{,}9$, $1{,}99$ và $1{,}999$, còn phía sau thì đều bằng $0$. Không con số nào hợp với cả hai bên, nên đạo hàm tại $10$ không tồn tại. Khi đạo hàm tồn tại, ta nói $f$ **khả vi** tại điểm ấy.

## Độ dốc và một đường cong thứ hai

Hãy vẽ thời gian theo chiều ngang, quãng đường theo chiều lên. Khi ấy tỉ sai phân là **độ dốc**, hay hệ số góc, của đường thẳng đi qua hai điểm trên đường cong: lên bao nhiêu, chia cho sang phải bấy nhiêu. Khi điểm thứ hai trượt về phía điểm thứ nhất, đường thẳng xoay dần, và độ dốc của đường ấy tiến gần $f'(10)$ bao nhiêu cũng được. Đường thẳng qua điểm đang xét và có đúng độ dốc $f'(10)$ gọi là **tiếp tuyến**.

![Hình 3. Những đường thẳng đi qua điểm ứng với thời điểm 10 và một điểm thứ hai. Điểm thứ hai càng gần thì đường thẳng càng gần tiếp tuyến, có độ dốc 2.](figs/03-vi.svg)

Tại $10$, tiếp tuyến là $y=10+2\,(t-10)$. Nút bấc sẽ đi như thế nếu từ lúc này giữ nguyên tốc độ: sau $12$ giây sẽ ở mét thứ $14$. Thật ra lúc ấy nút bấc đã ở $14{,}4$, vì vẫn tiếp tục nhanh lên.

Trong phép tính trên, số mười chẳng có gì đặc biệt. Tại thời điểm $a$ bất kỳ, tỉ sai phân là $\frac a5+\frac h{10}$, nên

$$f'(a)=\frac a5.$$

Tại thời điểm $5$, tốc độ của nút bấc là $1$ mét trên giây, tại thời điểm $12$ là $2{,}4$. Mỗi thời điểm có một con số riêng, nên đạo hàm cũng là một hàm số. Ta vẽ hàm số này bên dưới đường cong thứ nhất. Chỗ nào đường trên dốc thì chỗ ấy đường dưới cao.

![Hình 4. Trên: quãng đường của nút bấc. Dưới: đạo hàm. Độ dốc của đường trên ở mỗi thời điểm là độ cao của đường dưới ở cùng thời điểm.](figs/04-vi.svg)

Đâu chỉ có nút bấc là thay đổi. Với những đại lượng khác, người ta hay viết $x$ thay cho $t$. Lấy $x^2$ tại điểm $a$. Độ thay đổi là $(a+h)^2-a^2=2ah+h^2$, chia cho $h$ được $2a+h$, và khi $h\to0$ thì chỉ còn $2a$. Năm hàm số kia cũng tính như thế.

| Hàm số | Tỉ sai phân tại $a$ | Đạo hàm tại $a$ |
|---|---|---|
| hằng số $c$ | $0$ | $0$ |
| $mx$ | $m$ | $m$ |
| $x^2$ | $2a+h$ | $2a$ |
| $x^3$ | $3a^2+3ah+h^2$ | $3a^2$ |
| $\frac1x$, với $a\ne0$ | $-\frac1{a(a+h)}$ | $-\frac1{a^2}$ |
| $\sqrt x$, với $a>0$ | $\frac1{\sqrt{a+h}+\sqrt a}$ | $\frac1{2\sqrt a}$ |

Với $\frac1x$, dấu trừ cho biết giá trị đang giảm. Hàng cuối có một mẹo: nhân cả tử và mẫu của tỉ số với tổng hai căn, khi ấy trên tử chỉ còn đúng $h$.

## Chạm một lần đâu phải là luật

Ở trường, ta vẽ tiếp tuyến của đường tròn, và đường ấy chạm đường tròn đúng một lần. Oliver kết luận: thế thì gọi là tiếp tuyến. Nhưng hàm số $x^3$ thì không thế. Tại $1$, đạo hàm bằng $3$, nên tiếp tuyến là $y=3x-2$. Đường này chạm đường cong tại $1$, chạy tiếp, rồi cắt lại chính đường cong ấy tại một điểm khác, tại $-2$. Còn tại $0$, tiếp tuyến là đường nằm ngang, vì $3\cdot0^2=0$, và ở đó đường cong còn chẳng chịu ở yên một phía. Ngay tại điểm tiếp xúc, đường cong cắt qua chính tiếp tuyến của mình.

![Hình 5. Lũy thừa bậc ba. Bên trái, tiếp tuyến tại 1 gặp lại đường cong. Bên phải, đường cong cắt qua tiếp tuyến tại 0.](figs/05-vi.svg)

Muốn biết tiếp tuyến, ta chỉ cần điểm tiếp xúc và độ dốc tại đó. Ra xa hơn, tiếp tuyến gặp lại đường cong bao nhiêu lần cũng được.

Con số trên đồng hồ tốc độ của xe đạp cũng ra đời như thế. Đồng hồ đo xem bánh xe quay một vòng mất bao lâu, rồi làm phép chia. Đó là tốc độ trung bình trên chừng hai mét. Quãng đo càng ngắn, con số trên mặt đồng hồ càng khớp với tốc độ tại đúng thời điểm ấy.

## Con đường đã đi

![Hình 6. Từ những dấu phấn đến câu trả lời.](figs/06-vi.svg)

::: {.verse}
**Điều bác thợ hỏi**

| Trong đúng một khoảnh khắc
| Chẳng đi được chút nào.
| Hỏi hai bên hàng xóm
| Xem mỗi bên ra sao.
|
| Bên trước, số leo dốc,
| Bên sau, số xuống dần.
| Số hai, không ai chạm,
| Mà bên nào cũng gần.
:::

Alice viết nốt câu thư: "Thưa bác, tốc độ là $2$ mét trên giây." Bà thợ xay đếm số chữ rồi sai con la mang thư ra bưu điện.

Hai hôm sau có thư trả lời. Bác thợ viết rất niềm nở, nhưng bác đã nghĩ kỹ. "Đúng thời điểm mười thì là hai, còn ngay trước và ngay sau đó lại là số khác," bác viết. "Vậy con số của cháu chẳng đúng được chút thời gian nào. Mà bánh xe của bác phải quay lâu hơn thế. Bác tin được con số ấy trong bao lâu?"

## Bí mật toán học

> **Tỉ sai phân.** Cho hàm số $f$ trên một khoảng chứa $a$, và $h\ne0$ đủ nhỏ để $a+h$ cũng thuộc khoảng ấy. Tỉ sai phân là $\frac{f(a+h)-f(a)}h$, tức hệ số góc của đường thẳng qua hai điểm của đồ thị.
>
> **Đạo hàm.** Nếu giới hạn
> $$f'(a)=\lim_{h\to0}\frac{f(a+h)-f(a)}h=\lim_{x\to a}\frac{f(x)-f(a)}{x-a}$$
> tồn tại và là một số thực thì $f$ khả vi tại $a$, và $f'(a)$ là đạo hàm của $f$ tại $a$.
>
> **Tiếp tuyến** là đường thẳng $y=f(a)+f'(a)\,(x-a)$.
>
> **Trên một khoảng.** Nếu $f$ có đạo hàm tại mọi điểm thì $f'$ cũng là một hàm số. Ở đầu mút của một đoạn, ta dùng giới hạn một phía.

Giới hạn hỏi về mọi $h$ nhỏ, dương cũng như âm, nhưng không bao giờ hỏi về $h=0$. Ở dạng thứ hai, $x$ thay cho $a+h$. Nếu $y=f(x)$, người ta còn viết $\frac{dy}{dx}$ thay cho $f'(x)$. Đó là một ký hiệu trọn vẹn, không phải phân số, nhưng nhắc ta nhớ đến những tỉ số đã sinh ra ký hiệu ấy.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Tỉ sai phân | Nút bấc giữa hai tiếng hô | Tốc độ trung bình, độ dốc giữa hai điểm |
| $\frac00$ | Hai nút bấm cùng một lúc | Lời nhắc: chỉ riêng khoảnh khắc ấy thì không có câu trả lời |
| Đạo hàm | Hai hàng số tiến dần tới 2 | Tốc độ tại một thời điểm |
| Tiếp tuyến | Đường trên hình vẽ nếu nút bấc giữ nguyên tốc độ | Lấy đường thẳng thay cho đường cong |
| $f'$ là hàm số | Đường cong thứ hai bên dưới đường thứ nhất | Thấy mọi tốc độ cùng một lúc |

## Thử nghĩ xem

1. Một hòn đá rơi được $5t^2$ mét sau $t$ giây. Sau $2$ giây, hòn đá rơi nhanh bao nhiêu? Làm sao kiểm tra lại mà không cần bảng sáu hàm số?
2. Bà thợ xay bảo: "Trong một phần trăm giây trước bánh xe, tốc độ trung bình là $1{,}999$. Vậy tốc độ thật là $1{,}999$, còn các cháu làm tròn." Bạn trả lời thế nào?
3. Tại những điểm nào thì đồ thị của $x^3$ có độ dốc $3$? Các tiếp tuyến tại đó có gì giống nhau?

::: {.answers}
**Lời giải.** 1. Tỉ sai phân tại $2$ là $\frac{5(2+h)^2-20}h=20+5h$, nên tốc độ là $20$ mét trên giây. Có thể kiểm tra với $h=0{,}1$, được $20{,}5$, và với $h=-0{,}1$, được $19{,}5$. 2. Trong một phần trăm giây sau bánh xe, tốc độ trung bình là $2{,}001$, và số này cũng có quyền tự nhận là tốc độ thật. Lấy thời gian ngắn hơn thì lại ra những tốc độ trung bình khác nữa, đôi một khác nhau. Số $2$ không nằm trong đó, nhưng là số duy nhất mà tất cả các số ấy tiến đến gần bao nhiêu cũng được, từ cả hai phía. 3. Từ $3a^2=3$ suy ra $a=1$ hoặc $a=-1$. Hai tiếp tuyến có cùng hệ số góc nên song song với nhau.
:::

## Ghi chú lịch sử

**Những đại lượng biết chảy.** Tháng 10 năm 1666, Isaac Newton viết một bản khảo luận về đề tài này. Ông hình dung một điểm vẽ nên đường cong, còn hai đường thẳng chuyển động cho biết hai tọa độ của điểm. Hai tọa độ là hai đại lượng đang chảy, ông gọi là *fluent*. Tốc độ của chúng, ông gọi là *fluxion*. Khi ấy độ dốc của tiếp tuyến là fluxion này chia cho fluxion kia. Bản khảo luận hồi đó không được in, nhưng nhiều nhà toán học đã đọc. Một tác phẩm lớn hơn về fluxion, viết năm 1671, cũng nằm đó cho đến khi John Colson in bản tiếng Anh năm 1736. Trong tên sách, cũng như trong thư của bác thợ, có một thứ đang chảy.

*Nguồn: J. J. O'Connor và E. F. Robertson, "The rise of calculus" và "Isaac Newton", MacTutor.*

**Những bóng ma.** Một lượng tăng thêm đã biến mất rồi mà vẫn còn tốc độ thì là cái gì? Triết gia George Berkeley hỏi như vậy về các fluxion. Ông nhắc lại câu trả lời rằng chúng là vận tốc của những lượng tăng đang tan biến, rồi viết tiếp: những lượng ấy chẳng phải là đại lượng hữu hạn, chẳng phải là vô cùng bé, mà cũng chẳng phải là không có gì. "Ta không thể gọi chúng là bóng ma của những đại lượng đã khuất hay sao?" MacTutor viết rằng lời phê bình ấy có cơ sở và quan trọng, vì đã khiến các nhà toán học đi tìm một nền móng rõ ràng. Trong định nghĩa ngày nay chẳng có lượng nào tan biến: $h$ không bao giờ bằng $0$.

*Nguồn: J. J. O'Connor và E. F. Robertson, "George Berkeley", MacTutor.*
