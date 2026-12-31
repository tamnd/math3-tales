---
title: Bao nhiêu chuyến là đủ?
form: 2
quote: "Tôi không đòi sự thật. Tôi cần một con số, nó được sai đến đâu, và mấy khi thì sai quá."
by: "Cô thư ký phòng quản lý cảng, tay mở nắp bút đỏ"
---

Cô thư ký phòng quản lý cảng có ba cây bút thì hai cây mực đỏ. Chiều hôm sau cô cầm tờ giấy của ông Arthur xuống đò, ngồi vào khoang như ngồi trong phòng làm việc của mình, rồi mở một cuốn sổ đăng ký dày như ổ bánh mì.

"Đồng xu nào lái đò thì phải vào sổ," cô nói, "kèm theo xác suất ra ngửa."

"Một nửa," ông Arthur đáp.

"Ai bảo thế?" cô thư ký hỏi. Cuốn sổ nhật ký cũ thì cô không nhận, vì nó đã hai lần rơi xuống nước. Phải tung lại đồng xu, và phải định số lần tung trước lần đầu tiên. Gần chừng nào? Con số ghi vào sổ được sai chưa tới một phần trăm. Chắc đến đâu? Cứ hai mươi cuộc đếm như thế thì nhiều nhất là một cuộc được sai quá mức ấy. Muộn là bao giờ? Chỗ này cô để trống, và cô đặt cây bút ngay bên cạnh.

![Hình 1. Ba câu hỏi bằng mực đỏ. Hai câu đã có lời đáp.](figs/01-vi.svg)

## Năm nghìn đêm

Không ai biết xác suất ra ngửa của đồng xu này, nên cô bé Alice gọi nó là $p$. Họ sẽ tung $n$ lần rồi ghi lại tỉ lệ ngửa. Lời hứa ở truyện 10.2 đúng cho mọi đồng xu: xác suất để tỉ lệ ngửa cách $p$ ít nhất $d$ không vượt quá

$$\frac1{4n\,d^2}$$

Với $d=\frac1{100}$, số ấy là $\frac{2500}n$. Nó phải không vượt quá $\frac1{20}$, nên $n$ phải ít nhất là $50\,000$. Mỗi đêm ông Arthur đi mười chuyến. Vậy là 5000 đêm, tức hơn mười ba năm.

Ông Arthur chẳng bận việc gì khác. Cô thư ký thì có: mười ba năm nữa cô đã thôi làm ở đây.

## Điều mà lời hứa cũ không thấy

Một lời hứa có thể đúng mà vẫn quá dè dặt. Alice đem thử với đồng xu cân đối, vì ở đó mọi xác suất đều đếm được chính xác. Cô chọn khoảng cách lớn hơn, một phần mười. Với 100 lần tung, lệch từng ấy trở lên nghĩa là ít nhất 60 lần ngửa hoặc nhiều nhất 40 lần ngửa.

![Hình 2. Xác suất chính xác của số lần ngửa trong 100 lần tung một đồng xu cân đối. Các cột màu cam, từ 40 trở xuống và từ 60 trở lên, cộng lại bằng 0,057. Lời hứa cũ chỉ nói: không quá 0,25.](figs/02-vi.svg)

Với 1000 lần tung, lời hứa nhỏ đi mười lần, còn $0{,}025$. Xác suất chính xác thì chừng 3 phần 10 tỉ. Lời hứa bước xuống từng bậc cầu thang, còn sự thật đã rơi thẳng xuống vực.

Lý do nằm ở chỗ lời hứa ấy được làm từ gì. Nó chỉ dùng phương sai, tức là trung bình của bình phương độ lệch. Nó không biết rằng một nghìn lần tung gồm mười trăm độc lập với nhau. Muốn cả nghìn lần có tỉ lệ $0{,}6$ thì một trăm bị lệch là chưa đủ. Gần như trăm nào trong mười trăm ấy cũng phải lệch, mà xác suất của những việc độc lập thì nhân với nhau. Vì thế Alice đi tìm một thứ biết nhân.

## Tấm bảng đá

Cô thư ký cho mượn tấm bảng đá mà cô vẫn dùng để đếm thuyền. Họ viết lên đó số $1$. Mỗi lần ngửa thì số trên bảng được nhân với $1{,}5$. Mỗi lần sấp thì để nguyên.

::: {.verse}
**Tấm bảng đá**

| Bảng ghi số một nhỏ,
| Đồng xu bắt đầu rơi.
| Ngửa: thêm vào một nửa.
| Sấp: cứ để thế thôi.
|
| Nếu ngửa ra quá nhiều,
| Số cao như ngọn tháp.
| Tháp càng cao bao nhiêu
| Thì lại càng khó gặp.
|
| Lấy trung bình ở dưới
| Chia cho tháp ở trên,
| Biết tháp cao như thế
| Hiếm đến mức nào liền.
:::

![Hình 3. Tấm bảng trong ba lần tung. Sau ba lần tung một đồng xu cân đối, trung bình của số trên bảng là 1,25 × 1,25 × 1,25, khoảng 1,95.](figs/03-vi.svg)

Trung bình của một thừa số là $\frac{1+1{,}5}2=1{,}25$. Các lần tung độc lập với nhau, nên trung bình của tích bằng tích các trung bình, như ở Chương 4. Sau 100 lần tung, trung bình của số trên bảng là $1{,}25^{100}$. Nhưng nếu có ít nhất 60 lần ngửa thì số trên bảng ít nhất phải là $1{,}5^{60}$.

Đến đây chỉ cần lời hứa giản dị nhất của Chương 4: một số không bao giờ âm thì ít nhất bằng $a$ với xác suất không vượt quá trung bình của nó chia cho $a$. Vậy xác suất có ít nhất 60 lần ngửa trong 100 lần tung không vượt quá

$$\frac{1{,}25^{100}}{1{,}5^{60}}\approx0{,}133$$

Với ít nhất 600 lần ngửa trong 1000 lần tung, cả hai số mũ đều lớn gấp mười. Lời hứa mới là lũy thừa bậc mười của lời hứa trước: $0{,}133^{10}$, chừng 2 phần 1 tỉ. Đây chính là điều còn thiếu. Lời hứa cũ thì chia cho mười, lời hứa mới thì nâng lên lũy thừa mười.

Quá nhiều sấp cũng có xác suất đúng bằng quá nhiều ngửa. Tính cả hai phía thì ta nhân đôi lời hứa của tấm bảng:

| Số lần tung | Tỉ lệ lệch ít nhất 0,1: chính xác | Lời hứa cũ | Tấm bảng, cả hai phía |
|---:|---:|---:|---:|
| 100 | 0,057 | 0,25 | 0,27 |
| 1000 | 3 phần 10 tỉ | 0,025 | 4 phần 1 tỉ |

Với 100 lần tung, tấm bảng chẳng hơn gì. Về sau nó mới thắng, và thắng rất xa.

## Nhân với số nào?

Vì sao lại là $1{,}5$? Số nào lớn hơn $1$ cũng cho một lời hứa đúng. Họ thử bốn số cho trường hợp 60 lần ngửa trong 100 lần tung:

| Mỗi lần ngửa nhân với | Trung bình trên bảng chia cho ngọn tháp |
|---:|---:|
| 1,2 | 0,24 |
| 1,5 | 0,13 |
| 2 | 0,35 |
| 3 | 30 |

Nói rằng một xác suất không vượt quá $30$ thì đúng, nhưng chẳng giúp được ai. Thừa số là do ta tự chọn, nên ta lấy thừa số cho lời hứa nhỏ nhất. Với khoảng cách này, đó là $1{,}5$.

![Hình 4. Lời hứa cho ít nhất 60 lần ngửa trong 100 lần tung, ứng với từng thừa số. Điểm thấp nhất nằm ở 1,5.](figs/04-vi.svg)

## Một lời hứa cho mọi đồng xu

Đồng xu của ông Arthur có thể không cân, và khi ấy thừa số tốt nhất lại là số khác. Wassily Hoeffding đã tìm ra một lời hứa duy nhất dùng được cho tất cả. Lời hứa ấy chỉ cần các số độc lập, có cùng trung bình $m$, và số nào cũng nằm giữa $0$ và $1$. Khi đó xác suất để trung bình cộng của $n$ số cách $m$ ít nhất $d$ không vượt quá

$$2\,e^{-2nd^2}$$

Ở đây $e$ là $2{,}718\ldots$, còn số $2$ đứng đầu là vì có hai phía. Lời hứa này ta tạm công nhận; chứng minh nằm ở mục 10.3 của Math3 Handbook. Cốt lõi của chứng minh cũng là một tấm bảng. Một số bị giữ giữa $0$ và $1$ thì chỉ lệch được đến thế, và điều đó hạn chế tốc độ lớn lên của trung bình trên bảng.

Với cô thư ký, các số là $1$ cho ngửa và $0$ cho sấp, trung bình của chúng là $p$. Khi $d=\frac1{100}$, lời hứa là $2\,e^{-n/5000}$. Nó không vượt quá $\frac1{20}$ khi $e^{n/5000}$ ít nhất bằng $40$. Lôgarit tự nhiên của $40$ xấp xỉ $3{,}689$, nên $n$ phải ít nhất là $5000\cdot3{,}689$, và nếu giữ đủ chữ số thập phân thì được $18\,445$. Cô thư ký viết số ấy vào chỗ trống.

![Hình 5. Số đêm mà hai lời hứa đòi hỏi, mỗi đêm mười chuyến.](figs/05-vi.svg)

Vậy là 1845 đêm, hơn năm năm một chút. Không ai tung khéo hơn hay nhanh hơn. Chỉ nhờ một lý lẽ tốt hơn mà bớt được hơn tám năm.

## Chắc thì rẻ, gần thì đắt

Cô thư ký liền muốn biết những yêu cầu khác tốn bao nhiêu.

| Sai chưa tới | Trừ ra nhiều nhất | Lời hứa cũ | Lời hứa của Hoeffding |
|---:|---:|---:|---:|
| 0,03 | 1 trong 20 | 5556 | 2050 |
| 0,01 | 1 trong 20 | 50 000 | 18 445 |
| 0,01 | 1 trong 1000 | 2 500 000 | 38 005 |
| 0,001 | 1 trong 20 | 5 000 000 | 1 844 440 |

Hãy so hàng thứ hai với hàng thứ ba. Muốn sai ít đi năm mươi lần thì theo lời hứa cũ phải tung nhiều gấp năm mươi lần. Theo lời hứa mới thì chỉ chừng gấp đôi. Rồi so hàng thứ hai với hàng cuối. Muốn gần hơn mười lần thì ở cả hai cột đều phải tung nhiều gấp trăm lần. Chưa có lời hứa khéo léo nào thay đổi được chuyện ấy.

Cũng có thể đọc lời hứa theo chiều ngược lại. Ta định trước số lần tung rồi hỏi tỉ lệ sẽ ở gần chừng nào. Với 10 000 lần tung và hai mươi cuộc đếm được sai một, câu trả lời là $0{,}0136$. Tỉ lệ trong cuốn sổ cũ là $0{,}5043$. Giá mà cuốn sổ còn khô, cô thư ký đã có thể ghi: nằm giữa $0{,}4907$ và $0{,}5179$, theo một cách làm mà hai mươi cuộc đếm sai nhiều nhất một.

Cái do ngẫu nhiên sinh ra là dải số ấy chứ không phải con số của đồng xu. Nếu bốn mươi người giúp việc cùng tung đồng xu ấy, mỗi người 1000 lần, thì có bốn mươi dải, và được phép có tới hai dải trượt ra ngoài.

![Hình 6. Bốn mươi người giúp việc, mỗi người tung 1000 lần, do máy tính tung với số khởi đầu cố định. Mỗi dải kéo dài 0,043 về hai phía của một tỉ lệ. Có một dải trượt sát nút, không chứa giá trị đúng là một nửa.](figs/06-vi.svg)

## Người gian lận kiên nhẫn

Cậu bé Oliver thì cứ mong đồng xu bị lệch. Đồng xu lệch mới có chuyện để kể. Cậu có một kế hoạch, và cậu thấy nó chẳng có gì sai. Sáng nào cậu cũng sẽ tính dải số. Hễ dải ấy không chứa một nửa là cậu dừng cuộc đếm và chạy tới phòng quản lý cảng.

Lấy một đồng xu cân đối và 1000 đêm. Ai chỉ nhìn một lần, sau đêm cuối cùng, thì thấy một nửa nằm ngoài dải với xác suất $0{,}0067$. Ai sáng nào cũng nhìn và được dừng khi thích thì sẽ có một buổi sáng thấy nó nằm ngoài với xác suất $0{,}117$. Gần tới một phần tám. Người ấy không chỉ có một dịp để nhầm mà có tới một nghìn dịp.

![Hình 7. Xác suất để một đồng xu cân đối đã bị gọi là lệch, nếu sáng nào cũng nhìn. Đến buổi sáng thứ bốn mươi, nó vượt quá mức một phần hai mươi của cô thư ký.](figs/07-vi.svg)

Lời hứa chỉ dành cho một số lần tung đã nói trước. "Điền con số vào chỗ trống đã," cô thư ký bảo, "rồi mới tung lần đầu. Chỗ trống có ở đó là vì thế."

Cô còn phải hỏi thêm hai điều nữa. Các trường hợp có độc lập không? Không độc lập thì một lời hứa dựa vào phép nhân xác suất chẳng còn giá trị gì. Và có những cận nào biết trước khi đếm không? Với ngửa và sấp, đó là $0$ và $1$. Với bưu kiện nặng từ $0$ đến $20$ kilôgam, ta đo khoảng cách theo từng phần của $20$ kilôgam. Còn chiếc đèn lồng ở truyện 10.2, ánh sáng muốn rơi xa đến đâu cũng được, thì không có lời hứa kiểu này.

## Con đường đã đi

![Hình 8. Từ tấm bảng đá đến con số trong chỗ trống. Điều kiện được ghi bên cạnh bước cần đến nó.](figs/08-vi.svg)

::: {.verse}
**Ba câu hỏi mực đỏ**

| Gần bao, chắc mấy, nói ngay,
| Chưa tung đã nói, chớ thay giữa chừng.
| Chắc hơn, giá chẳng lẫy lừng,
| Gần thêm mới phải đi từng dặm xa.
| Muốn gần gấp chục thôi mà,
| Thì công phải gấp trăm là mới xong.
| Dừng khi thấy đẹp trong lòng,
| Thì bao lời hứa cũng không còn gì.
:::

Cô thư ký đóng dấu vào trang sổ. Cô đã bước lên cầu ván thì ông Arthur gọi với theo. "Vậy là năm năm nữa, tỉ lệ gần như chắc chắn ở gần. Đó là một buổi tối. Thế buổi tối sau đó thì sao, và mọi buổi tối khác nữa, trong một đêm không bao giờ hết? Nó có ở lại không?"

Cô thư ký nhìn mấy cây bút của mình. Cô không có màu mực nào cho câu ấy.

## Bí mật toán học

> **Tấm bảng đá (cận Chernoff).** Với biến ngẫu nhiên $X$ và mỗi $t\ge0$:
>
> $$\mathbb P(X\ge a)\le e^{-ta}\,\mathbb E\bigl[e^{tX}\bigr] .$$
>
> **Bất đẳng thức Hoeffding.** Cho $X_1,\dots,X_n$ độc lập, nhận giá trị trong $[a;b]$ và có cùng kỳ vọng $\mu$; gọi $\overline X_n$ là trung bình cộng của chúng. Với mỗi $\varepsilon>0$:
>
> $$\mathbb P\bigl(|\overline X_n-\mu|\ge\varepsilon\bigr)\le2\exp\!\left(-\frac{2n\varepsilon^2}{(b-a)^2}\right) .$$
>
> **Bao nhiêu là đủ?** Vế phải không vượt quá $\delta$ khi
>
> $$n\ge\frac{(b-a)^2}{2\varepsilon^2}\,\ln\frac2\delta .$$

Cách đọc các ký hiệu: $\exp(x)$ là một cách viết khác của $e^x$. Thừa số trên bảng là $e^t$; với tấm bảng của ta thì $e^t=1{,}5$, và $X$ là số lần ngửa. Các chữ Hy Lạp là $\varepsilon$, epsilon, chỉ gần chừng nào (ở trên là $d$); $\delta$, đenta, chỉ mức sai được phép; và $\mu$, muy, chỉ kỳ vọng, tức là trung bình lý thuyết (ở trên là $m$). $[a;b]$ là hai cận biết trước, $\ln$ là lôgarit tự nhiên.

Dòng đầu là lời hứa "trung bình chia cho $a$" dùng cho số trên bảng là $e^{tX}$: nếu $X\ge a$ thì số ấy ít nhất bằng $e^{ta}$. Ở dòng cuối, $\delta$ nằm trong lôgarit còn $\varepsilon$ nằm trong bình phương. Vì thế chắc thì rẻ mà gần thì đắt.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Ba câu hỏi trước khi đếm | Chỗ trống trong sổ đăng ký | Biết phải lấy bao nhiêu trường hợp |
| Chia, hay nâng lên lũy thừa | Cầu thang và vực | Hiểu vì sao lời hứa cũ quá dè dặt |
| Tấm bảng đá | Mỗi lần ngửa nhân với 1,5 | Biến một tổng thành một tích |
| Tự chọn thừa số | Điểm thấp nhất của đường cong | Lấy lời hứa tốt nhất trong nhiều lời hứa đúng |
| Chắc thì rẻ, gần thì đắt | Gấp đôi số lần tung, gấp trăm số lần tung | Lập kế hoạch cho một cuộc đếm |
| Nhìn một lần, đã định trước | Oliver chạy tới phòng quản lý cảng | Không dừng lại chỉ vì kết quả trông vừa ý |

## Thử nghĩ xem

1. Trong bảng, tỉ lệ được sai chưa tới $0{,}03$, hai mươi cuộc được sai một, và Hoeffding đòi 2050 trường hợp. Nếu chỉ được sai chưa tới $0{,}015$ thì cần chừng bao nhiêu?
2. Với 100 lần tung và khoảng cách $0{,}1$, công thức Hoeffding cho $2\,e^{-2}\approx0{,}27$. Lời hứa cũ cho $0{,}25$. Cả hai có thể cùng đúng không? Bạn dùng lời hứa nào?
3. Một quán trà hỏi 2050 người khách xem họ có thích món bánh mới không. Tất cả đều tới trên cùng một chuyến tham quan của hội thợ làm bánh. Lời hứa cho biết gì về mọi người khách trong năm?

::: {.answers}
**Lời giải.** 1. Gần gấp đôi thì cần gấp bốn, khoảng 8200 trường hợp. 2. Cả hai đều đúng, vì xác suất chính xác là $0{,}057$. Ta dùng lời hứa nhỏ hơn, ở đây là lời hứa cũ. 3. Không cho biết gì. Những người ấy không được chọn độc lập từ mọi người khách trong năm, mà lời hứa thì cần điều đó. Số người đông không chữa được chuyện này.
:::

## Ghi chú lịch sử

**Tung trước, học sau.** Wassily Hoeffding, sinh năm 1914, bắt đầu học kinh tế ở Berlin năm 1933 và chẳng bao lâu thấy môn ấy quá mơ hồ đối với mình. Ông bị sự ngẫu nhiên cuốn hút. Về sau ông nhớ lại rằng mình đã thực hiện những chuỗi dài lần tung ngẫu nhiên và ghi lại kết quả từ trước khi biết nhiều về lý thuyết xác suất. Năm 1934 ông chuyển sang học toán. Sau chiến tranh ông sang Mỹ và làm việc tại Đại học North Carolina ở Chapel Hill. Bài báo có bất đẳng thức trong truyện này ra năm 1963. Trong đó Hoeffding viết về tổng của những biến ngẫu nhiên độc lập có cận biết trước.

*Nguồn: MacTutor History of Mathematics, "Wassily Hoeffding"; W. Hoeffding, "Probability inequalities for sums of bounded random variables", Journal of the American Statistical Association 58 (1963).*

**Yêu cầu của chính Bernoulli.** Jacob Bernoulli cũng từng hỏi bao nhiêu trường hợp thì đủ, và ông đưa ra số cụ thể. Lấy một việc cứ 5 trường hợp thì xảy ra 3. Tỉ lệ được sai một phần năm mươi, và cứ 1001 cuộc đếm thì được sai quá một lần. Ước lượng của ông lớn hơn nhiều so với mức cần thiết, vì chứng minh của ông phải dè dặt ở từng bước. Ngày nay máy tính tìm được số nhỏ nhất đáp ứng yêu cầu ấy, đó là 6491. Công thức Hoeffding, vốn không biết xác suất là 3 phần 5, đòi 9503.

*Nguồn: E. Seneta, "A Tricentenary history of the Law of Large Numbers", Bernoulli 19 (2013), arXiv 1309.6488, mục 9. Con số cuối cùng được tính riêng cho cuốn sách này.*
