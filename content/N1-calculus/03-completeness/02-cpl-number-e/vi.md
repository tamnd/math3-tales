---
title: Con số trong âu thứ hai
form: 2
quote: "Tôi đòi lãi từng giây một, và được thêm nước dày bằng một hạt gạo. Tiền mực còn đắt hơn."
by: "Ông Kolumm, trên tờ đơn thứ 31.536.000"
---

Trong âu thứ hai có một mét nước là của ông Kolumm, và Văn phòng cảng phải trả lãi cho ông. Vào một mùa xuân khô hạn, văn phòng cần chỗ nước ấy quá, nên hợp đồng ghi lãi một trăm phần trăm một năm. Người thư ký thảo hợp đồng hôm đó đang vui. Ông ta viết thêm rằng người giữ âu muốn nhận lãi thành bao nhiêu phần cũng được.

Nhận một phần thì đơn giản. Tối cuối năm, người ta cho vào thêm một trăm phần trăm của một mét, và nước cao hai mét.

Nhận hai phần thì giữa năm ông được năm mươi phần trăm, cuối năm năm mươi phần trăm nữa. Giữa năm, một mét thành $1{,}5$ mét. Nhưng cuối năm ông được một nửa số nước đang có trong âu *lúc ấy*, mà một nửa của $1{,}5$ là $0{,}75$. Vậy nước cao $2{,}25$ mét. Một phần tư mét dôi ra là lãi của lãi.

Bây giờ trên tay ông có hai tờ đơn, còn trong đầu có một ý mới. Nếu đòi bốn phần thì sao? Mười hai phần? Mỗi ngày một phần?

## Mỗi phần đem lại bao nhiêu

Chia làm $n$ phần thì mỗi phần là $\frac1n$ số nước đang có trong âu. Vậy mỗi lần nhận lãi, chiều cao được nhân với $1+\frac1n$, và có $n$ lần như thế. Đến cuối năm, chiều cao tính bằng mét là

$$e_n=\Bigl(1+\frac1n\Bigr)^n.$$

| Số phần | Mỗi lần, chiều cao nhân với | Chiều cao sau một năm (m) |
|---:|---:|---:|
| 1 | 2 | 2,0000 |
| 2 | 1,5 | 2,2500 |
| 4 | 1,25 | 2,4414 |
| 12 | 1,0833 | 2,6130 |
| 365 | 1,0027 | 2,7146 |

![Hình 1. Một năm ở âu thứ hai, chia 1, 2, 4 và 12 phần. Càng nhiều bậc thì mỗi bậc càng thấp.](figs/01-vi.svg)

Các chiều cao $e_1,e_2,e_3$ và tiếp nữa làm thành một dãy, giống như các vạch phấn ở âu thứ nhất. Số đầu cho biết nước cao bao nhiêu nếu chia một phần, số thứ một trăm là nếu chia một trăm phần. Mỗi số là trọn một năm, sang số sau thì năm lại bắt đầu từ đầu.

Oliver nhìn cột cuối và thấy sắp có lụt. Thêm phần nào là thêm lãi của lãi, mà số phần thì muốn tăng bao nhiêu cũng được. Cậu bê luôn bữa sáng lên đầu tường.

Người thư ký nghe chuyện thì viết thư trả lời, giọng rất bình thản. Chia nhiều phần thì chiều cao được nhân với $1{,}0027$, rồi $1{,}0001$, cuối cùng chỉ còn hơn $1$ một chút xíu. Mà $1$ nhân $1$ nhân $1$ thì vẫn là $1$, nhân mấy lần cũng thế. Theo ông ta, ông Kolumm sẽ chẳng được giọt nào.

Cả hai đều thấy một điều đúng, nhưng mỗi người chỉ thấy một nửa. Số đem nhân tụt dần xuống $1$. Số lần nhân thì tăng mãi. Một bên kéo chiều cao xuống, một bên kéo lên, và đứng ngoài nhìn vào thì không ai biết bên nào thắng.

![Hình 2. Hai lực kéo ngược nhau. Càng chia nhiều phần, số đem nhân càng gần 1, nhưng số lần nhân càng nhiều.](figs/02-vi.svg)

## Thêm phần thì luôn thêm nước

Ở âu thứ nhất, chỉ cần biết hai điều: các vạch chỉ đi lên, và phía trên có cái chặn lại. Thế là đủ để nước dừng. Ở đây Alice cũng hỏi đúng hai điều ấy.

Điều thứ nhất: mỗi phần thêm vào có luôn đem lại thêm nước không? Bảng nói là có, trong năm hàng, nhưng bảng nào biết được hàng thứ sáu. Ta cần một lý do, và để có lý do thì cần một quy tắc nhỏ về lãi.

*Tính cả lãi của lãi thì không bao giờ thiệt hơn tính lãi thường.* Giả sử bạn được thêm một phần $x$ của số đang có, $m$ lần như vậy. Lãi thường mỗi lần đem lại $x$, tổng cộng $mx$. Nếu tính cả lãi của lãi, mỗi lần bạn được $x$ phần của một số đã lớn lên, nên cuối cùng có ít nhất cũng bằng thế:

$$(1+x)^m\ge1+mx.$$

Quy tắc này dùng cho lúc mất cũng được. Nếu ba lần liền bạn mất một phần chín số đang có, thì phần chín thứ hai lấy từ một số đã nhỏ đi, nên lấy mất ít hơn. Vậy còn lại nhiều hơn $1-\frac39$. Tính ra là $0{,}702$ so với $0{,}667$. Đây là bất đẳng thức Bernoulli, đúng với mọi $x$ từ $-1$ trở lên.

![Hình 3. Ba lần liền mất một phần chín. Lấy từ phần còn lại thì mất ít hơn lấy từ số ban đầu.](figs/03-vi.svg)

Giờ so hai phần với ba phần. Chia hai phần thì mỗi lần nhân với $\frac32$, chia ba phần thì nhân với $\frac43$, kém $\frac32$ đúng một phần chín, vì $\frac32\cdot\frac89=\frac43$. Do đó

$$e_3=\Bigl(\frac43\Bigr)^3=\Bigl(\frac32\Bigr)^3\Bigl(1-\frac19\Bigr)^3>\Bigl(\frac32\Bigr)^3\cdot\frac23=\Bigl(\frac32\Bigr)^2=e_2.$$

Ta đọc chậm lại. Nhờ có phần thứ ba mà được nhân thêm một lần $\frac32$, nhưng cả ba thừa số đều kém đi một phần chín. Theo quy tắc nhỏ, mất ba lần như vậy vẫn còn hơn $\frac23$. Mà $\frac23$ thì vừa đủ lấy lại thừa số $\frac32$ mới thêm. Còn dư ra một ít, và đó là phần lời.

Từ $n$ phần lên $n+1$ phần cũng tính y như thế. Số đem nhân kém đi một phần $\frac1{(n+1)^2}$. Sau $n+1$ lần mất, phần còn lại lớn hơn $1-\frac1{n+1}$, và con số này vừa đủ lấy lại thừa số thêm vào. Vậy lúc nào cũng có $e_{n+1}>e_n$.

::: {.verse}
**Thêm mấy tờ đơn**

| Lãi theo từng tháng: chưa vừa,
| Viết đơn từng buổi sớm trưa mỗi ngày.
| Nước cao thêm một bàn tay.
| Viết từng giây một, mực dây khắp người.
| Nước lên một chút, trời ơi,
| Dày như hạt gạo, đành ngồi thở than.
| Càng chia, phần nhỏ vô vàn,
| Thêm bao nhiêu nữa chẳng tràn mốc ba.
:::

## Người giữ âu nhận thừa một phần

Điều thứ hai: phía trên các chiều cao ấy có cái gì chặn lại không? May sao một lần ghi nhầm của ông Kolumm lại giúp được. Trong đống đơn có một năm ông nhận thừa một phần: thỏa thuận là mười hai phần, ông ký nhận mười ba. Năm gian như thế thì kết thúc cao hơn năm ngay. Ta viết

$$f_n=\Bigl(1+\frac1n\Bigr)^{n+1}.$$

Với $n=1$ thì được $4$, rồi $3{,}375$, rồi khoảng $3{,}16$. Chiều cao của năm ngay thì tăng, chiều cao của năm gian lại *giảm*. Lý do vẫn là quy tắc nhỏ, nhưng lần này dùng cho lúc được. Vì $\frac32=\frac43\cdot\frac98$ nên

$$f_2=\Bigl(\frac43\Bigr)^3\Bigl(1+\frac18\Bigr)^3>\Bigl(\frac43\Bigr)^3\cdot\frac43=f_3,$$

bởi ba lần được thêm một phần tám đem lại ít nhất $\frac38$, mà $\frac38$ lớn hơn $\frac13$. Với $n$ nào cũng tính được như vậy.

Bây giờ ta có hai cột số. Chiều cao của năm ngay luôn thấp hơn chiều cao của năm gian đứng cạnh, mà bên gian thì kể từ $f_5\approx2{,}986$ chỉ có giảm. Vậy chiều cao của năm ngay không bao giờ tới ba mét. Dãy $e_n$ tăng và bị chặn trên, nên theo định lý hội tụ đơn điệu, dãy có giới hạn. Hóa ra Oliver cứ ăn sáng ở dưới nhà cũng được.

| Số phần | Năm ngay, $e_n$ | Thừa một phần, $f_n$ | Khoảng cách |
|---:|---:|---:|---:|
| 1 | 2,0000 | 4,0000 | 2,0000 |
| 10 | 2,5937 | 2,8531 | 0,2594 |
| 100 | 2,7048 | 2,7319 | 0,0270 |
| 1000 | 2,7169 | 2,7196 | 0,0027 |

![Hình 4. Năm ngay đi từ dưới lên, năm gian đi từ trên xuống, ở giữa có đúng một con số.](figs/04-vi.svg)

Khoảng cách ấy rộng bao nhiêu? Phần nhận thừa là $\frac1n$ số nước đang có trong âu, vậy

$$f_n-e_n=\frac{e_n}n<\frac3n.$$

Bạn nói phải gần bao nhiêu, thì từ một số $n$ nào đó trở đi hai cột gần nhau đến mức ấy. Hai cột khép dần lại, và cùng khép vào một con số. Số đó tên là $e$. Hàng nào của bảng cũng giữ $e$ ở giữa hai cột:

$$e\approx2{,}71828.$$

Thế là cuộc cãi nhau có thể kết thúc. Số $1$ của người thư ký sai, mà trận lụt của Oliver cũng sai. Hai lực kéo giữ nhau thăng bằng, ở một độ cao mà cả hai bên không ai đoán ra.

## Giá của một hạt gạo

Ông Kolumm vốn cẩn thận. Từ mỗi tháng một phần lên mỗi ngày một phần, nước cao thêm chừng mười xentimét. Ông bèn viết cho mỗi giây trong năm một tờ đơn, tất cả là $31\,536\,000$ tờ. Nước cao thêm chưa đầy bốn milimét.

![Hình 5. Đoạn cuối ngay dưới số e, vẽ phóng to. Đơn thì nhiều vô kể mà nước chẳng thêm bao nhiêu.](figs/05-vi.svg)

Khoảng cách trong bảng cho thấy lý do. Nó vào cỡ $2{,}7$ chia cho $n$. Muốn đúng thêm một chữ số thập phân thì phải chia thành số phần nhiều gấp mười. Dùng cách này để *tính* $e$ thì dở. Có những cách nhanh hơn nhiều. Tổng $1+1+\frac1{1\cdot2}+\frac1{1\cdot2\cdot3}+\cdots$ chỉ cần mười bốn số là đúng đến mười chữ số thập phân, tuy trong âu thứ hai không có gì cho ta biết vì sao. Nhưng chính những tờ đơn cho ta thấy $e$ *là* gì.

Số $e$ không chỉ dùng cho nước. Khi một thứ lớn lên ở mọi thời điểm, và mỗi lúc lớn thêm theo tỉ lệ với cái đang có, thì trong năm không còn bậc nào nữa, chỉ còn chỗ tận cùng của bảng. Nếu tốc độ là một trăm phần trăm một năm thì một mét thành $e$ mét, ba mét thành $3e$ mét. Lúc đầu có bao nhiêu nước thì hệ số vẫn là $e$. Một năm hay một giờ cũng không khác, miễn là lãi một trăm phần trăm cho quãng thời gian ấy.

## Con đường đã đi

![Hình 6. Từ một bản hợp đồng viết vội đến một con số.](figs/06-vi.svg)

::: {.verse}
**Hai bức tường**

| Dãy này leo lên mãi,
| Dãy kia xuống dần dần.
| Khoảng giữa ngày càng hẹp,
| Hai bên càng sát gần.
|
| Còn lại chi ở giữa?
| Ghé tai lại mà nghe:
| Hơn hai, chưa tới ba,
| Tên một chữ thôi: e.
:::

Ông Kolumm viết $e$ vào tờ khai của âu thứ hai. Người thư ký gửi thư hỏi chữ ấy đánh vần thế nào.

Cho đến lúc này nước vẫn dễ tính. Ở âu thứ nhất và âu thứ hai, mọi thứ chỉ đi một chiều. Nhưng phía trên âu thứ sáu có một con hải âu. Nó đậu xuống tường, bay lên, rồi đậu chỗ khác, khi bên trái, khi bên phải, và sẽ bay như thế mãi. Nó không theo chiều nào, cũng chẳng có kế hoạch gì. Với một con chim như vậy, có điều gì nói được một cách chắc chắn không?

## Bí mật toán học

> **Số $e$.** Dãy $e_n=\left(1+\frac1n\right)^n$ tăng, dãy $f_n=\left(1+\frac1n\right)^{n+1}$ giảm, và $e_n<f_n$. Cả hai hội tụ đến cùng một số
> $$e=\lim_{n\to\infty}\Bigl(1+\frac1n\Bigr)^n\approx2{,}71828.$$
>
> **Với mọi $n$** ta có $e_n<e<f_n$, và khoảng cách là $f_n-e_n=\frac{e_n}n<\frac3n$.
>
> **Bất đẳng thức Bernoulli.** Với $x\ge-1$ và mọi số tự nhiên $m$, $(1+x)^m\ge1+mx$.

Dòng chữ nhỏ dưới $\lim$ nói rằng $n$ tăng ra vô cực. Dãy $f_n$ có giới hạn cũng nhờ định lý ấy: dãy giảm và luôn ở trên $2$. Hai giới hạn bằng nhau vì khoảng cách giữa hai dãy tiến đến $0$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| $\left(1+\frac1n\right)^n$ | Một năm với $n$ tờ đơn | Lãi của lãi, và mọi thứ lớn thêm theo một phần của chính nó |
| Hai lực kéo ngược nhau | Người thư ký và Oliver | Lời nhắc: "$1$ lũy thừa rất cao" chưa chắc bằng $1$ |
| Bất đẳng thức Bernoulli | Một phần chín của chỗ còn lại ít hơn một phần chín của cả | So sánh lũy thừa mà không cần máy tính |
| Hai cột số | Năm ngay và năm gian | Giữ giới hạn từ hai phía, biết rõ sai số |
| Khoảng cách $\frac{e_n}n$ | Mỗi giây một tờ đơn, được một hạt gạo | Biết kết quả tốt đến đâu khi còn chưa biết $e$ |

## Thử nghĩ xem

1. Người thư ký nói $1{,}0027$ gần bằng $1$, mà $1$ lũy thừa bao nhiêu cũng bằng $1$. Ông ta sai ở đâu?
2. Người ta để âu thứ hai yên trong hai năm, mỗi năm chia $n$ phần. Khi $n$ tăng mãi, nước tiến đến độ cao nào?
3. Alice muốn biết $e$ với sai số không quá một phần trăm đơn vị. Nếu cô chỉ biết khoảng cách nhỏ hơn $\frac3n$ thì bao nhiêu phần là đủ? Cô được phép lấy số ở chính giữa $e_n$ và $f_n$.

::: {.answers}
**Lời giải.** 1. Ông ta cho số đem nhân đi đến tận cùng trước, rồi mới đếm xem nhân bao nhiêu lần. Nhưng cả hai cùng thay đổi theo một số $n$. Nếu số đem nhân đứng yên ở $1{,}0027$ mà số lần nhân cứ tăng thì chiều cao vượt mọi mức. Nếu cả hai cùng đi thì kết quả nằm đâu đó ở giữa, và ở đây là $e$. 2. Sau năm thứ nhất có $e_n$ mét nước. Sang năm thứ hai, mỗi mét lại thành $e_n$ mét. Vậy chiều cao là $e_n\cdot e_n$, tiến đến $e^2\approx7{,}39$. 3. Số $e$ nằm giữa hai giá trị, nên số ở chính giữa sai nhiều nhất là nửa khoảng cách, tức là nhỏ hơn $\frac{3}{2n}$. Với $n=150$ thì đó là một phần trăm.
:::

## Ghi chú lịch sử

**Ở giữa hai và ba.** Năm 1683, Jacob Bernoulli xét bài toán lãi kép, tức là lãi của lãi, và hỏi điều gì xảy ra nếu lãi được cộng vào ở mọi thời điểm. Ông thử tìm giới hạn của $\left(1+\frac1n\right)^n$ và chứng minh được giới hạn ấy phải nằm giữa $2$ và $3$. Theo MacTutor, có thể coi đây là giá trị gần đúng đầu tiên của $e$, và cũng là lần đầu tiên một con số được định nghĩa bằng giới hạn. Ông không nhận ra con số ấy có liên quan đến logarit, thứ mà người ta đã dùng từ lâu.

*Nguồn: J. J. O'Connor và E. F. Robertson, "The number e", MacTutor.*

**Công việc của người chép sổ.** Năm 1854, William Shanks tính $e$ đến rất nhiều chữ số thập phân. Glaisher kiểm tra lại, thấy $137$ chữ số đầu đúng, sau đó thì gặp một chỗ sai. Shanks sửa lại và đưa ra $205$ chữ số. Với tổng tính nhanh thì cần khoảng $120$ số để được $200$ chữ số. Còn với những tờ đơn của âu thứ hai, một năm phải chia thành nhiều phần hơn số giọt nước trong mọi đại dương.

*Nguồn: J. J. O'Connor và E. F. Robertson, "The number e", MacTutor.*
