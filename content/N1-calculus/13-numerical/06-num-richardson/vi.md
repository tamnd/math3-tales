---
title: Hai đáp số sai làm nên một đáp số tốt
form: 2
quote: "Tôi đã đọc hết bốn mươi trang. Không trang nào nhắc đến phép trừ."
by: "Người đưa thư"
---

Ai cũng bảo Oliver vứt con số của cậu đi, mà cậu nhất định không vứt. Bữa sáng thứ Bảy, cậu đặt con số ấy cạnh đĩa của mình: 708,33 thùng, lần này ghi hai chữ số sau dấu phẩy. Phía bên kia bàn là số của Alice, 697,02. Cả hai đều gác ván lên cùng một hàng đinh, cậu hai tấm, cô bốn tấm. Trưa nay Sở Thủy lợi phải có lượng nước của khoảng từ một giờ đến hai giờ Chủ nhật trước, đo bằng thước thẳng, sai không quá một phần mười thùng.

"Số của tớ gần hơn," Alice nói. "Số của cậu thì để nhóm bếp."

Bác giữ cống thích bữa sáng yên ổn, nên bác đề nghị lấy số ở chính giữa, 702,7. Lấy thế có tốt hơn không? Hôm thứ Sáu họ đã thấy đường cong lưu lượng võng xuống. Vì vậy ván gác lên đó luôn tính dôi ra, dù là hai tấm hay bốn tấm. Con số đúng nằm dưới 697,02, còn số ở giữa lại nằm trên. Làm lành kiểu ấy chỉ là đi lùi về phía con số tệ hơn.

![Hình 1. Cả hai số đều cao quá, và số ở giữa cũng vậy. Con số đúng nằm đâu đó bên trái cả hai.](figs/01-vi.svg)

Nhưng thấp hơn bao nhiêu? Khó là ở chỗ ấy. Thanh nan đã gãy, mà Sở thì không nhận thước cong.

## Hai chiếc đồng hồ

Giáo sư Abel đặt thìa xuống và kể về hai chiếc đồng hồ. Cả hai đều đi trước giờ thật, và chiếc này đi trước nhiều gấp bốn lần chiếc kia. Chiếc tốt hơn chỉ mười hai giờ năm phút, chiếc tệ hơn chỉ mười hai giờ hai mươi. Vậy bây giờ là mấy giờ?

Hai chiếc cách nhau 15 phút. Nếu chiếc tốt hơn đi trước một khoảng nào đó thì chiếc tệ hơn đi trước bốn khoảng như thế, và ở giữa là ba khoảng. Vậy một khoảng là 5 phút, và bây giờ đúng trưa. Không chiếc nào chỉ đúng trưa, nhưng xem cả hai thì biết là đúng trưa.

"Thế ai nói cho cháu biết là gấp bốn lần?" Alice hỏi, rồi cô nhớ ra ai đã nói. Ván ngắn đi một nửa thì sai số còn khoảng một phần tư. Hôm thứ Sáu họ đã thấy điều đó ở những khe hở giữa ván và đường cong. Ván của Oliver dài gấp đôi ván của cô, nên sai số của cậu gấp khoảng bốn lần sai số của cô.

$$\begin{gathered}708{,}33-697{,}02=11{,}31\\ 11{,}31:3=3{,}77\\ 697{,}02-3{,}77=693{,}25\end{gathered}$$

![Hình 2. Khoảng cách giữa hai số dài bằng ba sai số. Lùi thêm một sai số nữa sang trái thì gặp con số tốt hơn.](figs/02-vi.svg)

Oliver nhìn mấy dòng này một lúc. Rồi cậu nói rằng số của cậu cũng được việc đấy chứ, mà được việc chính vì nó sai gấp bốn. Cậu muốn có giấy chứng nhận hẳn hoi.

Cậu nói đúng. Nếu hai sai số bằng nhau thì hai con số cũng bằng nhau, và chẳng ai học được gì từ chúng. Thứ giúp được ta là một con số tệ hơn mà ta biết nó tệ hơn bao nhiêu lần. Số lần ấy, ở đây là 4, ta gọi là **hệ số**. Cách dùng này gọi là **phép ngoại suy Richardson**. Tìm một số nằm giữa hai số đã biết là nội suy. Ở đây số cần tìm nằm ngoài cả hai, nên gọi là ngoại suy. Quy tắc là

$$\text{số mới}=\text{số tốt hơn}-\frac{\text{số tệ hơn}-\text{số tốt hơn}}{3}$$

::: {.verse}
**Hai chiếc đồng hồ**

| Hai đồng hồ chỉ quá trưa,
| Cái năm phút lẻ, cái vừa hai mươi.
| Cái sai gấp bốn mỉm cười:
| "Mười lăm phút đó, xin mời chia ba."
| Được năm, bớt nốt, thế là
| Đúng trưa rồi đấy, cả nhà vào ăn.
:::

## Đường thẳng qua hai con số sai

Chuyện này vẽ ra cũng được. Sai số gần bằng một số cố định nhân với bình phương bề rộng của dải. Vậy đừng vẽ các con số theo bề rộng mà hãy vẽ theo bình phương của bề rộng. Dải của Oliver rộng nửa giờ, bình phương là $\frac14$. Của Alice là $\frac1{16}$. Nếu sai số bằng đúng số cố định ấy nhân với bình phương thì mọi con số tính bằng ván nằm trên một đường thẳng, và ở chỗ 0 đường này chạm con số đúng. Không ai gác được ván rộng bằng 0. Nhưng kẻ một đường thẳng qua hai điểm rồi xem nó đi tới đâu thì ai cũng làm được.

![Hình 3. Các số tính bằng ván, vẽ theo bình phương bề rộng. Đường thẳng qua hai số trong đó đến chỗ 0 ở độ cao 693,25. Số của một tấm ván duy nhất, 750, nằm hơi lệch khỏi đường. Thang số bên trái bắt đầu từ 680.](figs/03-vi.svg)

Số của một tấm ván cũng có trong hình, nhưng không nằm hẳn trên đường thẳng. Quy luật bình phương không hoàn toàn chính xác. Ngoài phần đi theo bình phương, mỗi sai số còn một phần dư nhỏ, và khi dải hẹp dần thì phần dư này giảm nhanh hơn. Quy luật ấy đúng cho mọi đường cong đủ trơn đến tận hai đầu mút. Đó là một định lý của Euler và Maclaurin, và ở đây ta tin mà không chứng minh.

## Cây thước bị cấm

Alice vẫn nhìn con số 693,25. Cô đã gặp số này rồi, trên bức tường ngoài sân, viết bằng phấn của bác giữ cống, ngay dưới chỗ thanh nan hôm qua. Đó là con số của cây thước cong.

Có phải tình cờ không? Lấy ba cái đinh có chiều cao trái, giữa, phải, rồi xem mỗi cái được tính bao nhiêu.

| Chiều cao trung bình theo | trái | giữa | phải |
|---|---:|---:|---:|
| một tấm ván | $\frac12$ | 0 | $\frac12$ |
| hai tấm ván | $\frac14$ | $\frac12$ | $\frac14$ |
| bốn lần dòng hai tấm ván | 1 | 2 | 1 |
| trừ đi dòng một tấm ván | $\frac12$ | 2 | $\frac12$ |
| chia cho 3 | $\frac16$ | $\frac46$ | $\frac16$ |

Dòng cuối là 1, 4, 1 chia cho sáu, đúng là quy tắc Simpson. (Số tốt hơn trừ một phần ba khoảng chênh cũng bằng bốn lần số tốt hơn trừ số tệ hơn, rồi tất cả chia cho 3.) Vậy là không có thanh nan mà họ vẫn có con số của thanh nan.

![Hình 4. Mỗi cái đinh được tính bao nhiêu, với một tấm ván, với hai tấm ván và khi trộn hai số ấy. Trộn xong thì được trọng số của thanh nan.](figs/04-vi.svg)

Người đưa thư đã để lại cuốn nội quy trên ghế băng cho khỏi ai quên. Giáo sư Abel đọc hết cả bốn mươi trang. Thước cong bị cấm ở ba chỗ. Về phép trừ thì không có chữ nào.

## Làm thêm lần nữa

Nhưng 693,25 đã đúng đến một phần mười chưa? Người ký tên là bác giữ cống, nên bác hỏi.

Vẫn còn con số thứ ba, số của một tấm ván duy nhất, 750. Đem trộn với số của Oliver theo cách vừa rồi thì được 694,44. Vậy là bây giờ có hai số đã trộn, 694,44 và 693,25, và lại một số tệ hơn, một số tốt hơn. Có làm lại lần nữa được không? Được, nhưng hệ số không còn là 4. Số đã trộn là số của nan, mà hôm thứ Sáu ta đã thấy: dải hẹp đi một nửa thì nan sai ít đi chừng 16 lần. Vậy lần này khoảng chênh dài bằng 15 sai số:

$$\begin{gathered}694{,}44-693{,}25=1{,}19\\ 1{,}19:15\approx0{,}08\\ 693{,}25-0{,}08=693{,}17\end{gathered}$$

Vậy 693,25 có lẽ cao quá 0,08, và số mới hẳn phải tốt hơn thế. Đây là ước lượng chứ chưa phải lời hứa, vì 16 chỉ là con số gần đúng.

Còn chính các lần đo thì sao? Trong bảng chúng được ghi đến một phần mười, nên mỗi số có thể sai 0,05. Mọi quy tắc ở đây đều lấy trung bình các lần đo, và không lần đo nào bị tính âm. Vì thế kết quả cũng chỉ xê dịch nhiều nhất 0,05. Giá mà bác chỉ ghi tròn thùng thì có thể lệch tới nửa thùng, và trộn kiểu gì cũng không gỡ được sai số ấy. Bác giữ cống ghi 693,2, tạm bằng bút chì.

Các con số xếp thành một tam giác. Cột đầu là số tính bằng ván. Ở mỗi cột sau, một số được trộn từ số bên trái nó và số nằm ngay trên số bên trái ấy, như các mũi tên ở Hình 5. Lần trộn đầu gỡ phần sai theo bình phương bề rộng, lần sau gỡ phần theo lũy thừa bốn, rồi đến lũy thừa sáu. Vì thế hệ số lần lượt là 4, 16 và 64.

| Số tấm ván | Thẳng | Trộn với 4 | Trộn với 16 | Trộn với 64 |
|---:|---:|---:|---:|---:|
| 1 | 750 | | | |
| 2 | 708,3333 | 694,4444 | | |
| 4 | 697,0238 | 693,2540 | 693,1746 | |
| 8 | 694,1219 | 693,1545 | 693,1479 | 693,1475 |

Dòng cuối cần chín lần đo. Bốn số còn thiếu là do giáo sư Abel tính từ đường cong hôm thứ Sáu của ông, 1000 chia cho thời gian. Nếu đường cong ấy đúng thì giờ đó có 693,1472 thùng. Vậy riêng tám tấm ván thì sai gần cả một thùng, còn số ở cuối dòng chỉ sai ba phần vạn. Đi từ trái sang phải không ai đo thêm lần nào. Chỉ cần cột đầu là đủ, vì sai số của cột ấy theo một quy luật.

![Hình 5. Tam giác. Mỗi số bên phải được làm từ hai số ở bên trái nó. Dưới mỗi số có ghi sai số, tính bằng thùng.](figs/05-vi.svg)

## Có đúng là giảm bốn lần không?

Bây giờ Oliver muốn đem trộn tất cả mọi thứ. Cậu lấy ví dụ có chỗ xuất phát dựng đứng hôm thứ Sáu, $1000\sqrt t$ từ 0 đến 1. Ở đó ván tính thiếu.

| Số tấm ván | Lượng nước | Tăng so với dòng trên |
|---:|---:|---:|
| 1 | 500,0 | |
| 2 | 603,6 | 103,6 |
| 4 | 643,3 | 39,7 |

Trộn với hệ số 4, cậu được 656,5. Con số đúng là 666,7. Trộn xong thì tốt hơn ván, nhưng vẫn sai 10 thùng, mà nhìn vào chẳng thấy có gì sai.

Thật ra trước khi trộn đã có thể biết. Nếu mỗi sai số bằng một phần tư sai số ở dòng trên thì sai số lần lượt là 16 phần, 4 phần và 1 phần. Khi ấy các bước nhảy giữa những con số là 12 và 3, và bước sau cũng bằng một phần tư bước trước. Vậy hãy chia các bước nhảy cho nhau. Với dòng nước của bác giữ cống, $41{,}67:11{,}31$ được chừng 3,7, gần với 4. Còn ở đây, $103{,}6:39{,}7$ được 2,6. Vậy ở đây hệ số không phải là 4.

Các bước nhảy cho ta biết điều này mà không cần con số đúng, và vì thế chúng mới có ích: ba con số tính bằng ván là đủ để thử. Đây là phép thử, chưa phải chứng minh, nhưng ai bỏ qua nó thì sẽ không nhận ra lúc quy luật là một quy luật khác. Vậy hệ số đúng thì lấy ở đâu? Khi đường cong xuất phát dựng đứng như $\sqrt t$, sai số đi theo lũy thừa $h^{1{,}5}$ của bề rộng chứ không theo $h^2$. Điều này ta cũng tin mà không chứng minh. Khi $h$ giảm một nửa, sai số nhỏ đi $2^{1{,}5}\approx2{,}83$ lần. Nếu trộn với 2,83 thay cho 4 thì được khoảng 665.

![Hình 6. Chỗ xuất phát dựng đứng, vẽ theo bình phương bề rộng. Các điểm không nằm trên một đường thẳng, và đường thẳng qua hai điểm trong đó trượt khỏi con số đúng 10 thùng. Thang số bắt đầu từ 580.](figs/06-vi.svg)

## Con đường đã đi

![Hình 7. Hai con số sai, thêm một quy luật cho sai số, làm nên một số tốt hơn. Trước hết phải hỏi quy luật có đúng không. Nếu đúng thì làm lại được lần nữa. Nếu không thì phải tìm hệ số đúng.](figs/07-vi.svg)

Mười giờ hai mươi, bác giữ cống tô lại con số 693,2 bằng mực rồi bỏ vào phong bì. Mấy hôm trước, hôm nào con số cũng về sát giờ, còn hôm nay thừa ra những một tiếng bốn mươi phút. Bác tra dầu cho cái chuông và cho bản lề cửa bếp. Oliver cũng đã có tờ giấy của mình, trên đó bác viết tay rằng con số 708,33 đã sai một cách có ích.

Rồi bác nhìn lên tờ lịch. Mai là Chủ nhật, Sở đóng cửa, và bác không có câu hỏi nào cho buổi trưa. Bốn người, hai cỗ máy bằng đồng và một gian bếp thì làm gì, vào một ngày không ai cần con số nào?

## Bí mật toán học

> **Phép ngoại suy Richardson.** Cho các số $T(h)$ phụ thuộc bề rộng $h$, với
> $$T(h)=I+c\,h^p+\text{phần dư giảm nhanh hơn }h^p$$
> Ở đây $I$ là con số đúng, $p>0$ đã biết, còn $c$ không phụ thuộc $h$. Khi đó
> $$\frac{2^p\,T\bigl(\frac h2\bigr)-T(h)}{2^p-1}=I+\text{phần dư giảm nhanh hơn }h^p$$
>
> **Tam giác.** Gọi $R_{k,0}$ là số tính bằng quy tắc hình thang với $2^k$ đoạn, và với $1\le j\le k$ đặt
> $$R_{k,j}=\frac{4^j\,R_{k,j-1}-R_{k-1,j-1}}{4^j-1}$$
> Cột $j=1$ là quy tắc Simpson. Nếu $f$ có đạo hàm liên tục mọi cấp trên $[a,b]$ thì sai số ở cột $j$ giảm ít nhất nhanh như $h^{2j+2}$.

Cách đọc các ký hiệu: $T(h)$ là số tệ hơn, $T\bigl(\frac h2\bigr)$ là số tốt hơn. Số $2^p$ là hệ số: sai số nhỏ đi ngần ấy lần khi $h$ giảm một nửa. Với ván thì $p=2$, và hệ số là 4. Trong $R_{k,j}$, chỉ số đầu đếm dòng, chỉ số sau đếm cột, cả hai đều đếm từ 0.

Vì sao phần đầu đúng? Hãy viết quy luật ấy hai lần. Với $p=2$, bốn lần số tốt hơn là $4I+4c\cdot\frac{h^2}4$ cộng một phần dư, tức là $4I+c\,h^2$ cộng một phần dư. Trừ đi $T(h)=I+c\,h^2$ cộng một phần dư. Còn lại $3I$ cộng một phần dư. Số $c$ đã biến mất, và không ai cần biết nó là bao nhiêu.

Quy luật cho ván là công thức Euler-Maclaurin, ta tin mà không chứng minh, và điều nói về các cột cũng dựa vào công thức này. Nó nói rằng với $f$ trơn, trong sai số chỉ có các lũy thừa chẵn của $h$: trước hết là $h^2$, rồi $h^4$, rồi $h^6$. Lũy thừa đầu được nhân với $c=\frac1{12}\bigl(f'(b)-f'(a)\bigr)$. Mỗi cột của tam giác gỡ đi một lũy thừa.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Khoảng chênh cho biết sai số | Hai đồng hồ cách nhau 15 phút, tức là 3 sai số | Sửa một con số mà không cần biết số đúng |
| Lấy số ở giữa không giúp được | Cả hai số nằm cùng một phía | Để đừng làm lành quá sớm |
| Vẽ theo bình phương bề rộng | Đường thẳng kéo dài đến 0 | Thấy vì sao cách này được |
| Trộn hai tấm ván với một tấm | 1, 4, 1 | Có quy tắc Simpson mà không cần nan |
| Tam giác | Từ trái sang phải với 4, 16, 64 | Nhiều chữ số từ ít lần đo |
| Chia các bước nhảy | 3,7 gần 4, còn 2,6 thì không | Thử quy luật trước đã |

## Thử nghĩ xem

1. Một số bằng 10 khi bề rộng là 1 và bằng 7 khi bề rộng là $\frac12$. Số tốt hơn là bao nhiêu, nếu sai số thay đổi theo bình phương bề rộng? Còn nếu theo chính bề rộng?
2. Tính $T_1$ và $T_2$ cho $x^3$ từ 0 đến 2 rồi trộn với 4. Diện tích đúng là 4. Kết quả có như bạn chờ đợi không?
3. Với bề rộng 1, $\frac12$ và $\frac14$, một quy tắc cho 20, 14 và 11. Hệ số là 2 hay 4? Hãy trộn hai số cuối với hệ số ấy.

::: {.answers}
**Lời giải.** 1. Theo bình phương thì hệ số là 4: $7-\frac33=6$. Theo chính bề rộng thì hệ số là 2: $7-\frac31=4$. Vẫn hai số ấy, quy luật khác thì đáp số khác. 2. $T_1=\frac22(0+8)=8$ và $T_2=5$, nên trộn lại được $5-\frac33=4$. Kết quả chính xác, vì đây là quy tắc Simpson, mà quy tắc này chính xác với đường bậc ba. 3. Các bước nhảy là 6 và 3, nên hệ số là khoảng 2. Trộn lại được $11-\frac31=8$. Hai số đầu cũng cho $14-\frac61=8$, và điều này ủng hộ số 2.
:::

## Ghi chú lịch sử

**Già hơn cái tên.** Tam giác này mang tên Werner Romberg, người công bố bài "Vereinfachte numerische Integration" ở Trondheim năm 1955. Một trường hợp riêng đã có trong công trình của Lewis Fry Richardson năm 1927. Colin Maclaurin dùng những ý tương tự từ năm 1742. Năm 1654, Christiaan Huygens cũng làm đúng phép tính ấy để tìm số π, tuy có tác giả cho rằng ông làm vì một lý do khác. Richardson từng là nhà hóa học ở công ty National Peat Industries, và ở đó ông phải tìm xem nước chảy qua than bùn ra sao. Vì bài toán này mà ông nghĩ ra cách tính bằng sai phân hữu hạn. Năm 1922 ông in một cuốn sách về dự báo thời tiết bằng tính toán.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Werner Romberg" và "Lewis Fry Richardson", MacTutor History of Mathematics Archive, Đại học St Andrews.*
