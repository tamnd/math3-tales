---
title: Nút bấc và chiếc đồng hồ bấm giờ
form: 2
quote: "Chỗ nào trên máng cũng có người thấy nút bấc. Đương sự khai rằng không hề dừng lại ở chỗ nào."
by: "Chiếc đồng hồ bấm giờ, ra làm chứng"
---

Bức thư có hai trang. Trang đầu, bác thợ đóng bánh xe hỏi thăm bà thợ xay, hỏi thăm con la của bà, rồi hỏi thăm món bánh bà cho bác mùa đông năm ngoái. Trang sau chỉ có một câu hỏi. Bánh xe nước cũ ở cối xay đã gãy tan, bác đang đóng bánh mới, mà bánh xe nào cũng chỉ đóng cho một tốc độ. *Đúng vào khoảnh khắc nước tới bánh xe thì nước chảy nhanh bao nhiêu? Xin đừng gửi số trung bình. Tôi cưa gỗ rồi đấy.*

Bà thợ xay người to lớn, lông mày lúc nào cũng dính bột. Bà đọc to bức thư cho ba vị khách nghe rồi đưa bút cho cô bé Alice. Alice viết "Thưa bác, tốc độ là", rồi cô dừng lại, và mực khô dần. Trong một khoảnh khắc, một giọt nước chỉ ở một chỗ, chẳng đi đâu cả. Vậy làm sao mà nhanh được?

## Mười mét, một mét, một gang tay

Ít ra thì cũng đo được. Nước chảy xuống theo một cái máng thẳng ghép bằng ván, từ cửa nước đến chỗ đặt bánh xe dài mười mét. Bánh xe không còn, nên chẳng có gì chắn đường, và qua chỗ ấy máng vẫn chạy tiếp. Bà thợ xay kéo cửa nước lên, một nút bấc cưỡi lên dòng nước đầu tiên, còn cậu bé Oliver cầm phấn chạy theo bên cạnh. Alice cầm đồng hồ bấm giờ, cứ tròn một giây lại hô, và nghe tiếng hô là cậu đánh dấu chỗ nút bấc.

| Giây | 0 | 1 | 2 | 3 | 5 | 9 | 10 | 11 | 12 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Mét | 0 | 0,1 | 0,4 | 0,9 | 2,5 | 8,1 | 10 | 12,1 | 14,4 |

![Hình 1. Cái máng và các dấu phấn của mười giây đầu. Nút bấc cần đúng mười giây để tới chỗ đặt bánh xe.](figs/01-vi.svg)

Các dấu phấn đều theo một quy tắc: sau $t$ giây, nút bấc cách cửa nước $\frac{t^2}{10}$ mét. Ta coi như ở giữa các dấu, quy tắc ấy vẫn đúng. Gọi quãng đường là $f(t)$, vậy $f(t)=\frac{t^2}{10}$, và $f(10)=10$ là chỗ đặt bánh xe.

**Tốc độ trung bình** là quãng đường chia cho thời gian đi hết quãng ấy. Cả cái máng thì mười mét trong mười giây, tức $1$ mét mỗi giây. Nhưng mấy giây đầu nút bấc chỉ nhích từng chút, đến cuối thì Oliver phải chạy. Con số này vì thế quá nhỏ so với đoạn cuối, mà bánh xe lại đặt ở cuối. Tốt hơn là chỉ lấy giây cuối cùng, hoặc một phần mười giây cuối, hoặc một phần trăm. Không ngón tay cái nào bấm nhanh đến thế, nhưng quy tắc thì tính được.

| Thời gian | Quãng trước bánh xe | Trung bình | Quãng sau bánh xe | Trung bình |
|---|---:|---:|---:|---:|
| 1 giây | 1,9 m | 1,9 | 2,1 m | 2,1 |
| 1 phần mười | 0,199 m | 1,99 | 0,201 m | 2,01 |
| 1 phần trăm | 0,01999 m | 1,999 | 0,02001 m | 2,001 |

![Hình 2. Các số trung bình trước bánh xe tăng dần tới 2, các số sau bánh xe giảm dần về 2. Độ cao không vẽ đúng tỉ lệ.](figs/02-vi.svg)

Bây giờ thì nhìn ra được rồi. Từ hai phía, các số trung bình khép dần vào một số, và số ấy là $2$. Ta gọi đó là tốc độ của nút bấc *tại khoảnh khắc* $10$.

## Khoảng thời gian ngắn nhất

Oliver nảy ra một ý để khỏi phải tính phần còn lại của bảng. Thời gian ngắn đã tốt, ngắn hơn lại càng tốt, vậy tốt nhất là không mất chút thời gian nào. Cậu bấm hai nút đồng hồ cùng một lúc. Quãng đường: không. Thời gian: không. Cậu lấy số nọ chia cho số kia, rồi báo cáo rằng nút bấc đứng yên.

::: {.verse}
**Ngón tay nhanh nhất**

| Bấm cho chạy, bấm cho dừng,
| Nút vừa qua một giọt, chừng còn lâu.
| Bấm hai lần sát bên nhau,
| Chẳng còn kẽ hở trước sau chút nào.
| Không đường, không phút, lạ sao!
| Hỏi rằng nhanh chậm thế nào, ai hay?
:::

Nhưng $\frac00$ không phải là $0$. Phân số $\frac wz$ hỏi: số nào nhân với $z$ thì được $w$? Với $\frac00$ thì $0$ cũng được, $2$ cũng được, mười bảy cũng được, vì số nào nhân với $0$ cũng bằng $0$. Ở đúng khoảnh khắc ấy, phép chia không trả lời.

Vậy ta không được đứng ở đúng khoảnh khắc ấy, nhưng muốn lại gần bao nhiêu cũng được. Cho $h$ là một khoảng thời gian khác $0$. Nếu $h$ dương, ta nhìn quãng thời gian sau khoảnh khắc $10$. Nếu $h$ âm, ta nhìn quãng thời gian trước đó. Tốc độ trung bình từ $10$ đến $10+h$ là

$$\frac{f(10+h)-f(10)}h=\frac{\frac{(10+h)^2}{10}-10}h=\frac{2h+\frac{h^2}{10}}h=2+\frac h{10}.$$

Ở bước cuối ta đã chia cho $h$, nên $h$ không được bằng $0$. Giờ thì cả cái bảng nằm gọn trong một biểu thức ngắn. Không có $h$ nào cho đúng số $2$, thế mà đánh cược thì không lần nào ta thua. Bà thợ xay nói phải gần đến mức nào, ví dụ chỉ được lệch dưới một phần nghìn. Alice đáp bằng một khoảng thời gian: mọi $h$ có độ lớn dưới một phần trăm, bên nào cũng được. Bà nêu độ lệch nào thì cô cũng có câu trả lời như thế. Ở Chương 5, đó chính là ý nghĩa của **giới hạn**.

Một tỉ số như vậy, độ thay đổi của quãng đường chia cho độ thay đổi của thời gian, gọi là **tỉ sai phân**. Số mà các tỉ sai phân khép dần vào khi $h\to0$ là **đạo hàm** của $f$ tại $10$. Ta viết $f'(10)=2$, đọc là "f phẩy của mười".

Hai bên, trước và sau khoảnh khắc ấy, phải cùng dẫn đến một số. Giả sử có người chắn một tấm ván ngay sau chỗ đặt bánh xe, đúng khoảnh khắc $10$ thì nút bấc đụng ván và nằm lại đó. Khi ấy các số trung bình phía trước vẫn là $1{,}9$, $1{,}99$ và $1{,}999$, còn phía sau thì đều bằng $0$. Không số nào hợp với cả hai bên, vậy đạo hàm tại $10$ không tồn tại. Nếu đạo hàm tồn tại, ta nói $f$ **khả vi** tại chỗ ấy.

## Độ dốc và một đường cong thứ hai

Hãy vẽ thời gian theo chiều ngang, quãng đường theo chiều lên. Khi ấy tỉ sai phân là **độ dốc**, hay hệ số góc, của đường thẳng đi qua hai điểm trên đường cong: lên bao nhiêu, chia cho sang phải bấy nhiêu. Khi điểm thứ hai trượt về phía điểm thứ nhất, đường thẳng xoay dần và tiến tới một vị trí cuối cùng. Đường cuối cùng ấy đi qua điểm đang xét và có độ dốc $f'(10)$. Đó là **tiếp tuyến**.

![Hình 3. Những đường thẳng đi qua điểm ứng với khoảnh khắc 10 và một điểm thứ hai. Điểm thứ hai càng gần thì đường thẳng càng gần tiếp tuyến, có độ dốc 2.](figs/03-vi.svg)

Tại $10$, tiếp tuyến là $y=10+2\,(t-10)$. Nút bấc sẽ đi như thế nếu từ lúc này giữ nguyên tốc độ: sau $12$ giây sẽ ở mét thứ $14$. Thật ra lúc ấy nút bấc đã ở $14{,}4$, vì vẫn tiếp tục nhanh lên.

Trong phép tính trên, số mười chẳng có gì đặc biệt. Ở khoảnh khắc $a$ bất kỳ, tỉ sai phân là $\frac a5+\frac h{10}$, nên

$$f'(a)=\frac a5.$$

Ở giây thứ $5$, tốc độ của nút bấc là $1$ mét mỗi giây, ở giây thứ $12$ là $2{,}4$. Vậy mỗi khoảnh khắc có một số riêng, và đạo hàm cũng là một hàm số. Ta vẽ hàm số này bên dưới đường cong thứ nhất. Chỗ nào đường trên dốc thì chỗ ấy đường dưới cao.

![Hình 4. Trên: quãng đường của nút bấc. Dưới: đạo hàm. Độ dốc của đường trên ở mỗi thời điểm là độ cao của đường dưới ở cùng thời điểm.](figs/04-vi.svg)

Đâu chỉ có nút bấc là thay đổi. Với sáu hàm số sau đây, phép chia làm được theo cùng một cách, và phần còn lại rất dễ đọc khi $h$ tiến về $0$.

| Hàm số | Tỉ sai phân tại $a$ | Đạo hàm tại $a$ |
|---|---|---|
| một số $c$ | $0$ | $0$ |
| $mx$ | $m$ | $m$ |
| $x^2$ | $2a+h$ | $2a$ |
| $x^3$ | $3a^2+3ah+h^2$ | $3a^2$ |
| $\frac1x$, với $a\ne0$ | $-\frac1{a(a+h)}$ | $-\frac1{a^2}$ |
| $\sqrt x$, với $a>0$ | $\frac1{\sqrt{a+h}+\sqrt a}$ | $\frac1{2\sqrt a}$ |

Cái gì đứng yên thì tốc độ là $0$. Cái gì đi đều thì ở đâu tốc độ cũng như nhau. Với $\frac1x$, dấu trừ cho biết giá trị đang giảm. Hàng cuối có một mẹo: nhân cả tử và mẫu của tỉ số với tổng hai căn, khi ấy trên tử chỉ còn đúng $h$.

## Chạm một lần đâu phải là luật

Ở trường, ta vẽ tiếp tuyến của đường tròn, và đường ấy chạm đường tròn đúng một lần. Oliver kết luận: thế thì gọi là tiếp tuyến. Nhưng lũy thừa bậc ba không chịu như vậy. Tại $1$, đạo hàm bằng $3$, nên tiếp tuyến là $y=3x-2$. Đường này chạm đường cong ở $1$, chạy tiếp, rồi đến $-2$ thì xuyên thẳng qua chính đường cong ấy lần nữa. Còn tại $0$, tiếp tuyến là đường nằm ngang, vì $3\cdot0^2=0$, và ở đó đường cong còn chẳng chịu ở yên một phía. Ngay tại điểm tiếp xúc, đường cong cắt qua chính tiếp tuyến của mình.

![Hình 5. Lũy thừa bậc ba. Bên trái, tiếp tuyến tại 1 gặp lại đường cong. Bên phải, đường cong cắt qua tiếp tuyến tại 0.](figs/05-vi.svg)

Ta nhận ra tiếp tuyến nhờ độ dốc ở một chỗ. Ở những chỗ khác, đường ấy làm gì cũng mặc.

Ai đọc tốc độ cũng đang dùng điều này. Đồng hồ xe đạp đo xem bánh xe quay một vòng mất bao lâu, rồi làm phép chia. Đó là tốc độ trung bình trên chừng hai mét. Quãng đo càng ngắn, con số trên mặt đồng hồ càng khớp với đạo hàm, và người đạp xe hầu như chẳng bao giờ hỏi mình đang nhìn số nào trong hai số ấy.

## Con đường đã đi

![Hình 6. Từ những dấu phấn đến câu trả lời.](figs/06-vi.svg)

::: {.verse}
**Điều bác thợ hỏi**

| Một khoảnh khắc ngắn ngủi
| Chẳng đi được chút nào.
| Hỏi hai bên hàng xóm
| Xem mỗi bên ra sao.
|
| Bên trước, số leo dốc,
| Bên sau, số xuống dần.
| Số hai, không ai chạm,
| Mà bên nào cũng gần.
:::

Alice viết nốt câu thư: "Thưa bác, tốc độ là $2$ mét mỗi giây." Bà thợ xay đếm số chữ rồi sai con la mang thư ra bưu điện.

Hai hôm sau có thư trả lời. Bác thợ viết rất niềm nở, nhưng bác đã nghĩ kỹ. "Đúng khoảnh khắc mười thì là hai, còn ngay trước và ngay sau đó lại là số khác," bác viết. "Vậy con số của cháu chẳng đúng được chút thời gian nào. Mà bánh xe của tôi phải quay lâu hơn thế. Tôi tin được con số ấy trong bao lâu?"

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

Giới hạn hỏi về mọi $h$ nhỏ, dương cũng như âm, nhưng không bao giờ hỏi về $h=0$. Ở dạng thứ hai, $x$ thay cho $a+h$. Nếu $y=f(x)$, người ta còn viết $\frac{dy}{dx}$ thay cho $f'(x)$. Đây là một ký hiệu liền, không phải phân số, nhưng nhắc ta nhớ đến những tỉ số đã sinh ra nó.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Tỉ sai phân | Nút bấc giữa hai tiếng hô | Tốc độ trung bình, độ dốc giữa hai điểm |
| $\frac00$ | Hai nút bấm cùng một lúc | Lời nhắc: chỉ riêng khoảnh khắc ấy thì không có câu trả lời |
| Đạo hàm | Hai hàng số khép dần vào 2 | Tốc độ tại một khoảnh khắc |
| Tiếp tuyến | Đường đi của nút bấc nếu giữ nguyên tốc độ | Lấy đường thẳng thay cho đường cong |
| $f'$ là hàm số | Đường cong thứ hai bên dưới đường thứ nhất | Thấy mọi tốc độ cùng một lúc |

## Thử nghĩ xem

1. Một hòn đá rơi được $5t^2$ mét sau $t$ giây. Sau $2$ giây, hòn đá rơi nhanh bao nhiêu? Làm sao kiểm tra lại mà không cần bảng sáu hàm số?
2. Bà thợ xay bảo: "Trong một phần trăm giây trước bánh xe, trung bình là $1{,}999$. Vậy tốc độ thật là $1{,}999$, còn các cháu làm tròn." Bạn trả lời thế nào?
3. Ở những chỗ nào thì lũy thừa bậc ba có độ dốc $3$? Các tiếp tuyến ở đó có gì giống nhau?

::: {.answers}
**Lời giải.** 1. Tỉ sai phân tại $2$ là $\frac{5(2+h)^2-20}h=20+5h$, nên tốc độ là $20$ mét mỗi giây. Có thể kiểm tra với $h=0{,}1$, được $20{,}5$, và với $h=-0{,}1$, được $19{,}5$. 2. Trong một phần trăm giây sau bánh xe, trung bình là $2{,}001$, và số này cũng có quyền tự nhận là tốc độ thật. Lấy thời gian ngắn hơn thì lại ra những số trung bình khác nữa, đôi một khác nhau. Số $2$ không nằm trong đó, nhưng là số duy nhất mà tất cả các số ấy tiến đến gần bao nhiêu cũng được, từ cả hai phía. 3. Từ $3a^2=3$ suy ra $a=1$ hoặc $a=-1$. Hai tiếp tuyến có cùng hệ số góc nên song song với nhau.
:::

## Ghi chú lịch sử

**Những đại lượng biết chảy.** Tháng 10 năm 1666, Isaac Newton viết một bản khảo luận về đề tài này. Ông hình dung một điểm vẽ nên đường cong, còn hai đường thẳng chuyển động cho biết hai tọa độ của điểm. Hai tọa độ là hai đại lượng đang chảy, ông gọi là *fluent*. Tốc độ của chúng, ông gọi là *fluxion*. Khi ấy độ dốc của tiếp tuyến là fluxion này chia cho fluxion kia. Bản khảo luận hồi đó không được in, nhưng nhiều nhà toán học đã đọc. Một tác phẩm lớn hơn về fluxion, viết năm 1671, cũng nằm đó cho đến khi John Colson in bản tiếng Anh năm 1736. Trong tên sách, cũng như trong thư của bác thợ, có một thứ đang chảy.

*Nguồn: J. J. O'Connor và E. F. Robertson, "The rise of calculus" và "Isaac Newton", MacTutor.*

**Những bóng ma.** Một lượng tăng thêm đã biến mất rồi mà vẫn còn tốc độ thì là cái gì? Triết gia George Berkeley hỏi như vậy về các fluxion. Ông nhắc lại câu trả lời rằng chúng là vận tốc của những lượng tăng đang tan biến, rồi viết tiếp: những lượng ấy chẳng phải là đại lượng hữu hạn, chẳng phải là vô cùng bé, mà cũng chẳng phải là không có gì. "Ta không thể gọi chúng là bóng ma của những đại lượng đã khuất hay sao?" MacTutor viết rằng lời phê bình ấy có cơ sở và quan trọng, vì đã khiến các nhà toán học đi tìm một nền móng rõ ràng. Trong định nghĩa ngày nay chẳng có lượng nào tan biến: $h$ không bao giờ bằng $0$.

*Nguồn: J. J. O'Connor và E. F. Robertson, "George Berkeley", MacTutor.*
