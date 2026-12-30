---
title: Con số trong âu thứ hai
form: 2
quote: "Tôi đòi lãi từng giây một, và được thêm nước dày bằng một hạt gạo. Tiền mực còn đắt hơn."
by: "Ông Kolumm, trên tờ khai thứ 31 536 000"
---

Trong âu thứ hai có một mét nước là của ông Kolumm, và Văn phòng cảng phải trả lãi cho ông. Vào một mùa xuân khô hạn, văn phòng cần chỗ nước ấy quá, nên hợp đồng ghi lãi một trăm phần trăm một năm. Người thư ký thảo hợp đồng hôm đó đang vui. Ông ta viết thêm rằng người giữ âu muốn chia ra nhận mấy kỳ cũng được.

Nhận một kỳ thì đơn giản. Tối cuối năm, người ta cho vào thêm một trăm phần trăm của một mét, và nước cao hai mét.

Nhận hai kỳ thì giữa năm ông được năm mươi phần trăm, cuối năm năm mươi phần trăm nữa. Giữa năm, một mét thành $1{,}5$ mét. Nhưng cuối năm ông được một nửa số nước đang có trong âu *lúc ấy*, mà một nửa của $1{,}5$ là $0{,}75$. Nước cao $2{,}25$ mét. Một phần tư mét dôi ra là lãi của lãi. Lãi tính trên cả phần lãi đã nhận như vậy gọi là *lãi kép*, còn lãi chỉ tính trên số ban đầu gọi là *lãi đơn*.

Bây giờ trên tay ông có hai tờ khai, còn trong đầu có một ý mới. Nếu đòi bốn kỳ thì sao? Mười hai kỳ? Mỗi ngày một kỳ?

## Mỗi kỳ đem lại bao nhiêu

Chia làm $n$ kỳ thì mỗi kỳ ông được thêm $\frac1n$ số nước đang có trong âu. Mỗi lần nhận lãi, chiều cao được nhân với $1+\frac1n$, và có $n$ lần như thế. Đến cuối năm, chiều cao tính bằng mét là

$$e_n=\Bigl(1+\frac1n\Bigr)^n.$$

| Số kỳ | Mỗi lần, chiều cao nhân với | Chiều cao sau một năm (m) |
|---:|---:|---:|
| 1 | 2 | 2,0000 |
| 2 | 1,5 | 2,2500 |
| 4 | 1,25 | 2,4414 |
| 12 | 1,0833 | 2,6130 |
| 365 | 1,0027 | 2,7146 |

![Hình 1. Một năm ở âu thứ hai, chia 1, 2, 4 và 12 kỳ. Càng nhiều bậc thì mỗi bậc càng thấp.](figs/01-vi.svg)

Các chiều cao $e_1,e_2,e_3$ và tiếp nữa làm thành một dãy, giống như các vạch phấn ở âu thứ nhất. Số đầu cho biết nước cao bao nhiêu nếu chia một kỳ, số thứ một trăm là nếu chia một trăm kỳ. Mỗi số ứng với một năm riêng, năm nào cũng khởi đầu từ một mét nước.

Oliver nhìn cột cuối và thấy sắp có lụt. Thêm kỳ nào là thêm lãi của lãi, mà số kỳ thì muốn tăng bao nhiêu cũng được. Cậu bê luôn bữa sáng lên đầu tường.

Người thư ký nghe chuyện thì viết thư trả lời, giọng rất bình thản. Chia nhiều kỳ thì chiều cao được nhân với $1{,}0027$, rồi $1{,}0001$, cuối cùng chỉ còn hơn $1$ một chút xíu. Mà $1$ nhân $1$ nhân $1$ thì vẫn là $1$, nhân mấy lần cũng thế. Theo ông ta, ông Kolumm sẽ chẳng được giọt nào.

Người thư ký chỉ nhìn hệ số nhân, và hệ số ấy tụt dần xuống $1$. Oliver chỉ nhìn số lần nhân, và số lần ấy tăng mãi. Mỗi người đúng phần của mình. Nhưng bên nào thắng?

![Hình 2. Hai lực kéo ngược nhau. Càng chia nhiều kỳ, hệ số nhân càng gần 1, nhưng số lần nhân càng nhiều.](figs/02-vi.svg)

## Thêm kỳ thì luôn thêm nước

Ở âu thứ nhất, chỉ cần biết hai điều: các vạch chỉ đi lên, và phía trên có trần. Biết hai điều ấy là biết nước sẽ dừng. Ở đây Alice cũng hỏi đúng hai điều ấy.

Điều thứ nhất: mỗi kỳ thêm vào có luôn đem lại thêm nước không? Bảng nói là có, trong năm hàng, nhưng bảng nào biết được hàng thứ sáu. Ta cần một lý do, và để có lý do thì cần một quy tắc nhỏ về lãi.

*Lãi kép không bao giờ thiệt hơn lãi đơn.* Giả sử mỗi lần bạn được thêm $x$ lần số đang có, chẳng hạn $x=\frac18$, và được $m$ lần như vậy. Tính lãi đơn thì mỗi lần được $x$, tổng cộng $mx$. Tính lãi kép thì mỗi lần được $x$ lần một số đã lớn lên, nên cuối cùng có ít nhất cũng bằng thế:

$$(1+x)^m\ge1+mx.$$

Quy tắc này dùng cho lúc mất cũng được. Nếu ba lần liền bạn mất một phần chín số đang có, thì phần chín thứ hai lấy từ một số đã nhỏ đi, nên lấy mất ít hơn. Do đó còn lại nhiều hơn $1-\frac39$. Tính ra là $0{,}702$ so với $0{,}667$. Đây là bất đẳng thức Bernoulli, đúng với mọi $x$ từ $-1$ trở lên. Dừng ở $-1$ là vì không ai mất nhiều hơn tất cả những gì mình có.

![Hình 3. Ba lần liền mất một phần chín. Lấy từ phần còn lại thì mất ít hơn lấy từ số ban đầu.](figs/03-vi.svg)

Giờ so hai kỳ với ba kỳ. Tính ra là $2{,}25$ so với khoảng $2{,}37$. Nhưng ta cần một lý do dùng được cho cả một trăm kỳ. Chia hai kỳ thì mỗi lần nhân với $\frac32$. Chia ba kỳ thì được nhân thêm một lần, nhưng chỉ nhân với $\frac43$. Số này kém $\frac32$ đúng một phần chín, vì $\frac32\cdot\frac89=\frac43$. Do đó

$$e_3=\Bigl(\frac43\Bigr)^3=\Bigl(\frac32\Bigr)^3\Bigl(1-\frac19\Bigr)^3>\Bigl(\frac32\Bigr)^3\cdot\frac23=\Bigl(\frac32\Bigr)^2=e_2.$$

Ta đọc chậm lại. Nhờ có kỳ thứ ba mà được nhân thêm một lần $\frac32$, nhưng cả ba hệ số nhân đều kém đi một phần chín. Theo quy tắc nhỏ, mất ba lần như vậy vẫn còn hơn $\frac23$. Mà $\frac32$ nhân $\frac23$ bằng $1$, nên nếu chỉ còn đúng $\frac23$ thì hòa. Ta còn hơn $\frac23$, nên có lời.

Từ $n$ kỳ lên $n+1$ kỳ cũng tính y như thế. Trước hết so hai hệ số nhân:

$$\frac{1+\frac1{n+1}}{1+\frac1n}=\frac{n\,(n+2)}{(n+1)^2}=1-\frac1{(n+1)^2}.$$

Mỗi hệ số trong $n+1$ hệ số nhân mất đi $\frac1{(n+1)^2}$ của chính nó. Theo quy tắc nhỏ, còn lại nhiều hơn $1-\frac{n+1}{(n+1)^2}$, tức là $\frac n{n+1}$. Hệ số được nhân thêm là $1+\frac1n$, tức là $\frac{n+1}n$. Hai số này nhân với nhau đúng bằng $1$, mà ta còn hơn thế. Cho nên lúc nào cũng có $e_{n+1}>e_n$.

::: {.verse}
**Thêm mấy tờ khai**

| Lãi theo từng tháng: chưa vừa,
| Lại đòi từng bữa, chẳng chừa một ngày.
| Nước cao thêm một bàn tay.
| Viết từng giây một, mực dây khắp người.
| Nước lên một chút, trời ơi,
| Dày như hạt gạo, đành ngồi thở than.
| Càng chia, phần nhỏ vô vàn,
| Thêm bao nhiêu cũng chẳng tràn mốc ba.
:::

## Người giữ âu nhận lố một kỳ

Điều thứ hai: phía trên các chiều cao ấy có trần không? May sao một lần ghi nhầm của ông Kolumm lại giúp được. Trong đống tờ khai có một năm ông nhận lố một kỳ: thỏa thuận là mười hai kỳ, ông ký nhận mười ba. Mỗi kỳ là một phần mười hai, nên kỳ thứ mười ba là nước không ai nợ ông. Năm nhận lố như thế kết thúc cao hơn năm nhận đúng. Ta viết

$$f_n=\Bigl(1+\frac1n\Bigr)^{n+1}.$$

Với $n=1$ thì được $4$, rồi $3{,}375$, rồi khoảng $3{,}16$. Chiều cao của năm nhận đúng thì tăng, chiều cao của năm nhận lố lại *giảm*. Lý do vẫn là quy tắc nhỏ, nhưng lần này dùng cho lúc được. Với hai kỳ, công thức cho $f_2=\left(\frac32\right)^3$. Vì $\frac32=\frac43\cdot\frac98$ nên

$$f_2=\Bigl(\frac43\Bigr)^3\Bigl(1+\frac18\Bigr)^3>\Bigl(\frac43\Bigr)^3\cdot\frac43=f_3,$$

bởi ba lần được thêm một phần tám đem lại ít nhất $\frac38$, mà $\frac38$ lớn hơn $\frac13$. Với $n$ nào cũng tính được như vậy, lần này là $n+1$ lần được thêm $\frac1{n(n+2)}$. Cộng lại, chúng đem lại ít nhất $\frac{n+1}{n(n+2)}$. Số này lớn hơn $\frac1{n+1}$, vì $(n+1)^2$ hơn $n(n+2)$ đúng một đơn vị.

Bây giờ ta có hai cột số, và năm nhận đúng luôn thấp hơn năm nhận lố đứng cạnh. Chiều cao thứ năm của cột nhận lố là $f_5\approx2{,}986$, các chiều cao sau đều thấp hơn. Do đó từ $n=5$ trở đi, chiều cao của năm nhận đúng luôn dưới $2{,}986$. Bốn chiều cao đầu của cột nhận đúng thì thấp hơn chiều cao thứ năm, vì cột này tăng. Tóm lại, năm nhận đúng không bao giờ tới ba mét. Dãy $e_n$ tăng và bị chặn trên, nên theo định lý hội tụ đơn điệu, dãy có giới hạn. Hóa ra Oliver cứ ăn sáng ở dưới nhà cũng được.

| Số kỳ | Năm nhận đúng, $e_n$ | Năm nhận lố, $f_n$ | Khoảng cách |
|---:|---:|---:|---:|
| 1 | 2,0000 | 4,0000 | 2,0000 |
| 10 | 2,5937 | 2,8531 | 0,2594 |
| 100 | 2,7048 | 2,7319 | 0,0270 |
| 1000 | 2,7169 | 2,7196 | 0,0027 |

![Hình 4. Các năm nhận đúng đi từ dưới lên, các năm nhận lố đi từ trên xuống, ở giữa có đúng một con số.](figs/04-vi.svg)

Khoảng cách ấy rộng bao nhiêu? Cuối năm nhận đúng, trong âu có $e_n$ mét nước. Kỳ nhận lố lấy thêm $\frac1n$ của số ấy. Mà $e_n$ nhỏ hơn $3$, nên

$$f_n-e_n=\frac{e_n}n<\frac3n.$$

Bạn nói phải gần bao nhiêu, thì từ một số $n$ nào đó trở đi hai cột gần nhau đến mức ấy. Hai cột khép dần lại, và cùng khép vào một con số. Số đó tên là $e$. Hàng nào của bảng cũng giữ $e$ ở giữa hai cột:

$$e\approx2{,}71828.$$

Cuộc cãi nhau có thể kết thúc. Người thư ký đoán $1$ là sai, mà trận lụt của Oliver cũng sai. Nước tiến đến một độ cao mà cả hai bên không ai đoán ra.

## Giá của một hạt gạo

Ông Kolumm vốn cẩn thận. Từ mỗi tháng một kỳ lên mỗi ngày một kỳ, nước cao thêm chừng mười xentimét. Ông bèn viết cho mỗi giây trong năm một tờ khai, tất cả là $31\,536\,000$ tờ. Nước cao thêm chưa đầy bốn milimét.

![Hình 5. Đoạn cuối ngay dưới số e, vẽ phóng to. Tờ khai thì nhiều vô kể mà nước chẳng thêm bao nhiêu. Các cột bị cắt ở phía dưới, nên chỉ so phần ngọn.](figs/05-vi.svg)

Khoảng cách trong bảng cho thấy lý do. Nó vào cỡ $2{,}7$ chia cho $n$. Nói chung, muốn đúng thêm một chữ số thập phân thì số kỳ phải nhiều gấp khoảng mười lần. Dùng cách này để *tính* $e$ thì dở. Có những cách nhanh hơn nhiều. Tổng $1+1+\frac1{1\cdot2}+\frac1{1\cdot2\cdot3}+\cdots$ chỉ cần mười bốn số là đúng đến mười chữ số thập phân, tuy trong âu thứ hai không có gì cho ta biết vì sao. Nhưng chính những tờ khai cho ta thấy $e$ *là* gì.

Số $e$ không chỉ dùng cho nước. Hãy nghĩ đến men trong khối bột làm bánh. Men không đợi đến cuối tháng mới sinh sôi. Khi còn đủ thức ăn, lúc nào men cũng nhiều thêm, và càng nhiều men thì càng thêm nhanh. Đó là lãi kép với số kỳ tăng mãi, và kết quả chỉ còn là con số mà bảng tiến đến. Nếu tốc độ là một trăm phần trăm một ngày thì sau ngày ấy một gam thành $e$ gam, ba gam thành $3e$ gam. Lúc đầu có bao nhiêu thì hệ số nhân vẫn là $e$. Một ngày hay một năm cũng không khác, miễn là lãi một trăm phần trăm cho quãng thời gian ấy.

## Con đường đã đi

![Hình 6. Từ một bản hợp đồng viết vội đến một con số.](figs/06-vi.svg)

::: {.verse}
**Hai bức tường**

| Dãy này leo lên mãi,
| Dãy kia xuống dần dần.
| Không bao giờ gặp mặt,
| Mà cứ sát lại gần.
|
| Còn lại chi ở giữa?
| Ghé tai lại mà nghe:
| Hơn hai, chưa tới ba,
| Tên một chữ thôi: e.
:::

Ông Kolumm viết $e$ vào tờ khai của âu thứ hai. Người thư ký gửi thư hỏi chữ ấy đánh vần thế nào.

Cho đến lúc này nước vẫn dễ tính. Ở âu thứ nhất và âu thứ hai, mọi thứ chỉ đi một chiều. Nhưng phía trên âu thứ sáu có một con hải âu. Nó đậu xuống tường, bay lên, rồi đậu chỗ khác, khi bên trái, khi bên phải, và sẽ bay như thế mãi. Nó không theo chiều nào, cũng chẳng có kế hoạch gì. Với một con chim như vậy, có nói chắc được điều gì không?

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
| $\left(1+\frac1n\right)^n$ | Một năm với $n$ tờ khai | Lãi kép, và mọi thứ lớn thêm theo một phần của chính nó |
| Hai lực kéo ngược nhau | Người thư ký và Oliver | Lời nhắc: "$1$ lũy thừa rất cao" chưa chắc bằng $1$ |
| Bất đẳng thức Bernoulli | Một phần chín của chỗ còn lại ít hơn một phần chín của cả | So sánh lũy thừa mà không cần máy tính |
| Hai cột số | Năm nhận đúng và năm nhận lố | Giữ giới hạn từ hai phía, biết rõ sai số |
| Khoảng cách $\frac{e_n}n$ | Mỗi giây một tờ khai, được một hạt gạo | Biết kết quả tốt đến đâu khi còn chưa biết $e$ |

## Thử nghĩ xem

1. Người thư ký nói $1{,}0027$ gần bằng $1$, mà $1$ lũy thừa bao nhiêu cũng bằng $1$. Ông ta sai ở đâu?
2. Người ta để âu thứ hai yên trong hai năm, mỗi năm chia $n$ kỳ. Khi $n$ tăng mãi, nước tiến đến độ cao nào?
3. Alice muốn biết $e$ với sai số không quá $0{,}01$. Nếu cô chỉ biết khoảng cách nhỏ hơn $\frac3n$ thì bao nhiêu kỳ là đủ? Cô được phép lấy số ở chính giữa $e_n$ và $f_n$.

::: {.answers}
**Lời giải.** 1. Ông ta cho hệ số nhân tiến đến $1$ trước, rồi mới đếm xem nhân bao nhiêu lần. Nhưng cả hai cùng thay đổi theo một số $n$. Nếu hệ số nhân đứng yên ở $1{,}0027$ mà số lần nhân cứ tăng thì chiều cao vượt mọi mức. Nếu cả hai cùng đi thì kết quả nằm đâu đó ở giữa, và ở đây là $e$. 2. Sau năm thứ nhất có $e_n$ mét nước. Sang năm thứ hai, mỗi mét lại thành $e_n$ mét. Vậy chiều cao là $e_n\cdot e_n$, tiến đến $e^2\approx7{,}39$. 3. Số $e$ nằm giữa hai giá trị, nên số ở chính giữa sai nhiều nhất là nửa khoảng cách, tức là nhỏ hơn $\frac{3}{2n}$. Với $n=150$ thì đó là $0{,}01$.
:::

## Ghi chú lịch sử

**Ở giữa hai và ba.** Năm 1683, Jacob Bernoulli xét bài toán lãi kép, tức là lãi của lãi, và hỏi điều gì xảy ra nếu lãi được cộng vào ở mọi thời điểm. Ông thử tìm giới hạn của $\left(1+\frac1n\right)^n$ và chứng minh được giới hạn ấy phải nằm giữa $2$ và $3$. Theo MacTutor, có thể coi đây là giá trị gần đúng đầu tiên của $e$, và cũng là lần đầu tiên một con số được định nghĩa bằng giới hạn. Ông không nhận ra con số ấy có liên quan đến logarit, thứ mà người ta đã dùng từ lâu.

*Nguồn: J. J. O'Connor và E. F. Robertson, "The number e", MacTutor.*

**Công việc của người thư ký.** Năm 1854, William Shanks tính $e$ đến rất nhiều chữ số thập phân. Glaisher kiểm tra lại, thấy $137$ chữ số đầu đúng, sau đó thì gặp một chỗ sai. Shanks sửa lại và đưa ra $205$ chữ số. Với tổng tính nhanh thì cần khoảng $120$ số để được $200$ chữ số. Còn với những tờ khai của âu thứ hai, một năm phải chia thành nhiều kỳ hơn số giọt nước trong mọi đại dương.

*Nguồn: J. J. O'Connor và E. F. Robertson, "The number e", MacTutor.*
