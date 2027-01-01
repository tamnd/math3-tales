---
title: Cỗ máy tính ba chữ số
form: 2
quote: "Tôi chẳng bao giờ sai nhiều. Tôi chỉ sai rất thường xuyên."
by: "bác Gilmirk, người báo hiệu ở Xưởng Tối"
---

Ở Xưởng Tối, chưa nghe chuông của bác Gilmirk thì chưa có gì được đi lên. Bác ngồi trong buồng báo hiệu, một cái hộp nhỏ bằng gỗ và kính nép bên giếng thang máy, với một ngọn đèn, một ấm nước, và một chiếc ghế ngồi lâu đến mức đã lún thành hình của bác. Người bác tròn trịa, tính bác thong thả. Trước khi rung chuông, bác chỉ cần biết một điều: trên sàn thang đang có bao nhiêu cân. Thang chở được $1200$ ki-lô-gam. Nặng hơn thế thì một cái chốt sắt sẽ giữ chặt sàn thang lại, chẳng ai bị làm sao, mà cũng chẳng ai đi được đến đâu.

Bác Gilmirk không làm tính. Việc ấy đã có cỗ máy tính lo. Máy bằng đồng thau, cao bằng cái bếp lò, có một tay quay bên hông. Ô kính trên mặt máy chỉ đủ chỗ cho ba chữ số. Những Người Đo Đạc Đầu Tiên, những người đã đục các gian xưởng này vào lòng đá, thấy rằng ba chữ số là gần đúng lắm rồi, và bác Gilmirk xưa nay vẫn coi họ là những người biết điều.

Sáng hôm ấy, trên sàn thang có một chiếc bánh xe gang nặng $1000$ ki-lô-gam. Bên cạnh nó, Alice và Oliver vừa chất xong một trăm hộp ốc vít để gửi lên thung lũng, mỗi hộp $4$ ki-lô-gam. Giáo sư Abel ngồi trên một hộp gần cuối và đọc báo. Khoan hãy cân với đong, Alice muốn biết cỗ máy này tính nết ra sao đã. Thế là cô bé hỏi nó một phần ba bằng bao nhiêu.

## Ô kính chứa được những gì

Các bánh răng quay, máy nghĩ một lát rồi hiện ra $0{,}333$. Cô nhân số ấy với $3$, máy hiện $0{,}999$. Máy không tính nhầm. Chỗ nào không vừa ô kính thì nó bỏ đi, thế thôi.

Trong ô kính có ba bánh số cho ba chữ số, và một bánh thứ tư nhỏ hơn cho biết dấu phẩy nằm ở đâu. Nhờ vậy máy hiện được $1230$, $12{,}3$ và $0{,}0123$, nhưng không hiện được $1234$. Lúc nào cũng chỉ có ba chữ số, còn dấu phẩy thì trôi lên trôi xuống giữa chúng. Vì thế người ta gọi những số như vậy là số **dấu phẩy động**. Trên mặt đồng có khắc một quy tắc, và Alice đọc khe khẽ, vì ở dưới ấy ai cũng nói khẽ. *Hãy tính thật đúng. Rồi hiện số gần nhất vừa ô kính. Nếu hai số ở hai bên cách đều, hãy hiện số lớn hơn.* Cứ mỗi lần quay tay, máy làm tròn như thế một lần.

![Hình 1. Số 1234 trong ô kính. Ba chữ số ở lại, bánh nhỏ cho biết đang đếm bằng chục, còn chữ số 4 bị rơi mất.](figs/01-vi.svg)

| Số thật | Ô kính hiện | Lệch đi | So với số thật |
|---|---:|---:|---:|
| $\frac13$ | 0,333 | 0,00033 | 0,10 % |
| $\frac23$ | 0,667 | 0,00033 | 0,05 % |
| 1234 | 1230 | 4 | 0,32 % |
| 0,04567 | 0,0457 | 0,00003 | 0,07 % |

Có số lệch hẳn bốn ki-lô-gam, có số chỉ lệch $0{,}00003$. Vậy mà ở cột cuối, số nào cũng khiêm tốn: chưa số nào lệch tới nửa phần trăm. Có phải nhờ may không?

## Vẫn cây thước ấy, dài ngắn khác nhau

Giữa $1$ và $10$, máy biết $1{,}00$, $1{,}01$, $1{,}02$ và cứ thế, mỗi vạch cách nhau $0{,}01$. Giữa $10$ và $100$, các vạch cách nhau $0{,}1$. Giữa $100$ và $1000$, chúng cách nhau $1$, còn trên $1000$ là $10$. Vẫn là một cây thước, chỉ những con số ghi trên đó thay đổi.

![Hình 2. Một cây thước, ba lần ghi số. Bên trái là đoạn đầu của mỗi cây, nhìn qua kính lúp: mỗi vạch ở đó là một số mà máy có.](figs/02-vi.svg)

Số thật rơi vào giữa hai vạch thì cách vạch gần nhất nhiều lắm là một nửa khoảng cách giữa hai vạch. Ở đầu mỗi cây thước, hai vạch cách nhau đúng một phần trăm của số đang đo. Càng về cuối, khoảng cách ấy so với số đang đo càng nhỏ. Vậy máy làm con số lệch đi nhiều nhất là nửa phần trăm, dù nó đang cân cả cái thang máy hay chỉ một con bọ chét. May rủi chẳng dính gì vào đây.

Khoảng cách từ $1$ đến số kế tiếp mà máy có gọi là **epsilon máy**, ký hiệu $\varepsilon$. Ở đây $\varepsilon=0{,}01$. Một nửa của nó là **đơn vị làm tròn** $u$, và ở đây $u=0{,}005$. Nếu kết quả đúng của một lần quay là $x$ thì ô kính hiện

$$x\,(1+\delta),\qquad \lvert\delta\rvert\le u.$$

Số $\delta$ nhỏ xíu ấy cho biết con số đã lệch đi mấy phần. Với một phần ba, nó bằng $-0{,}001$, vì $\frac13\cdot0{,}999=0{,}333$. Máy tính điện tử cũng làm gần như vậy, chỉ có ô kính dài hơn. Thường nó giữ $53$ chữ số $0$ và $1$, tức là gần bằng $16$ chữ số của ta. Gặp hai số ở hai bên cách đều, nó thường lấy số tận cùng bằng $0$ chứ không lấy số lớn hơn như cỗ máy ở đây. Epsilon của nó là $2^{-52}$, vào khoảng $2{,}2\cdot10^{-16}$.

## Một trăm hộp chẳng nặng gì

Giờ đến chuyện cái thang. Oliver được quay tay quay. Cậu bắt đầu bằng chiếc bánh xe, vì trong đám hàng trên sàn, nó to nhất. Ô kính hiện $1000$. Cậu cộng một hộp. Tổng đúng là $1004$. Trong ô kính, hai số ở hai bên nó là $1000$ và $1010$, mà $1000$ thì gần hơn. Thế là máy hiện $1000$. Cậu cộng hộp tiếp theo.

![Hình 3. Sau chiếc bánh xe, máy chỉ còn biết hàng chục. Số 1004 lùi về 1000.](figs/03-vi.svg)

| Số hộp đã cộng | Trên sàn thang | Trong ô kính | Mất trong lần quay này |
|---:|---:|---:|---:|
| 0 | 1000 | 1000 | 0 |
| 1 | 1004 | 1000 | 4 |
| 2 | 1008 | 1000 | 4 |
| 50 | 1200 | 1000 | 4 |
| 100 | 1400 | 1000 | 4 |

Lần nào máy cũng giữ đúng lời hứa: nó chỉ hụt $4$ trên $1004$, tức là $0{,}4$ phần trăm. Khổ nỗi nó hụt như thế một trăm lần, mà lần nào cũng hụt, chẳng lần nào dôi để bù lại. Bác Gilmirk nhìn ô kính, thấy $1000$ nhỏ hơn $1200$, bèn rung chuông. Thang máy đứng yên. Bác rung thêm một hồi to hơn chút nữa, phòng khi thang nghe chưa rõ.

Oliver ngẫm nghĩ kỹ lắm. Thứ gì thêm vào mà chẳng thêm gì thì không nặng. Máy bảo thêm một hộp vào chẳng thêm gì cả. Vậy cậu sẽ tự vác các hộp lên cầu thang cho thang máy đỡ mệt. Cậu ôm một lần mười hộp.

::: {.verse}
**Mười hộp nhẹ tênh**

| Thêm một hộp vào máy,
| Số chẳng nhích chút nào.
| Thêm chín mươi chín nữa,
| Vẫn một nghìn, lạ sao!
|
| Oliver ôm mười hộp
| Hăm hở lên cầu thang.
| Mới leo được hai bậc
| Đã ngồi phịch, ngỡ ngàng.
|
| Bốn cân thì máy bỏ,
| Bỏ một trăm lần liền.
| Bốn mươi cân trên gối
| Vẫn bốn mươi y nguyên.
:::

Trong lúc đó, Alice đã xóa ô kính và cộng các hộp trước. $4$, $8$, $12$, cứ thế cho đến $400$: số tự nhiên dưới $1000$ có nhiều nhất ba chữ số, nên chẳng mất gì. Sau cùng mới đến chiếc bánh xe, và $400+1000=1400$ cũng vừa ô kính. Vẫn ngần ấy hàng, vẫn cỗ máy ấy, mà lần này nó tính đúng. Bác Gilmirk cho bánh xe lên cùng năm mươi hộp, vừa khít $1200$, rồi mới cho lên năm mươi hộp còn lại.

![Hình 4. Cũng một trăm hộp ấy, cộng sau bánh xe và cộng trước bánh xe. Đường đứt nét là mức mà thang chở được.](figs/04-vi.svg)

Mỗi lần quay, máy chỉ có thể làm mất một phần của con số đang nằm trong ô kính. Con số ấy còn nhỏ thì phần mất cũng nhỏ. Nếu các số đều dương, hãy cho những số nhỏ vào trước. Đó là một thói quen tốt, tuy chưa phải lời bảo đảm.

## Mỗi cửa một con dấu

Tệ nhất thì có thể tệ đến đâu? Hãy coi mỗi phép cộng là một cái cửa. Cái gì đi qua cửa, tổng đã có hay số mới đến, đều bị đóng một con dấu, tức là bị nhân với một thừa số $1+\delta$. Cộng bốn số $a$, $b$, $c$, $d$ từ trái sang phải thì hai số đầu đi qua ba cửa, $c$ đi qua hai cửa, $d$ chỉ qua một. Ai đến trước thì bị đóng dấu nhiều nhất.

![Hình 5. Bốn số và ba cửa. Mỗi cửa đóng dấu lên tất cả những gì đi qua nó.](figs/05-vi.svg)

Sau $n$ con dấu, con số đã bị nhân với $n$ thừa số như vậy. Tích của chúng lệch khỏi $1$ được bao xa? Xét phía dưới trước: mỗi con dấu lấy đi nhiều nhất $u$ lần số đang còn, tức là không quá $u$ lần số ban đầu. Vậy ít nhất còn lại $1-nu$. Giờ đến phía trên: $(1+u)(1-u)=1-u^2$ nhỏ hơn $1$, nên $1+u$ nhỏ hơn $\frac1{1-u}$. Vậy $n$ con dấu làm tăng nhiều nhất là $\frac1{(1-u)^n}$ lần, và số này không quá $\frac1{1-nu}$. Miễn là $nu$ nhỏ hơn $1$, tích ấy bằng $1+\theta$ với

$$\lvert\theta\rvert\le\frac{nu}{1-nu}.$$

| Số con dấu $n$ | Máy của ta, $u=0{,}005$ | Máy tính điện tử, $u\approx1{,}1\cdot10^{-16}$ |
|---:|---:|---:|
| 10 | 5,3 % | $1{,}1\cdot10^{-15}$ |
| 100 | 100 % | $1{,}1\cdot10^{-14}$ |
| 1 000 000 | không hứa được gì | $1{,}1\cdot10^{-10}$ |

Với $n=10$, đó là $0{,}05$ chia cho $0{,}95$. Với $n=100$, đó là $0{,}5$ chia cho $0{,}5$, nghĩa là tổng có thể sai một lượng lớn bằng chính nó. Tức là $29$ phần trăm mà bác Gilmirk vừa bị mất vẫn còn nằm trong mức cho phép.

Các cỗ máy ở Xưởng Tối sống nhờ những tổng như vậy. Máy nào cũng có một tấm biển, tức là một bảng số. **Cú đẩy** là dãy số ta đặt lên các mặt số của máy. Muốn có một con số của kết quả, ta lấy một hàng trên tấm biển, nhân từng số trong hàng với số ở mặt số tương ứng, rồi cộng các tích lại. Mỗi tích bị đóng một con dấu lúc được nhân ra, rồi nhiều nhất $n-1$ con dấu nữa lúc cộng. Vậy với $n$ số hạng, chặn trên vừa rồi vẫn dùng được: sai số không quá $\frac{nu}{1-nu}$ lần tổng độ lớn của các tích, tất cả đều tính không kể dấu.

## Phép trừ hay mách lẻo

Vì sao phải bỏ dấu đi? Trong góc còn hai chiếc bánh xe nữa đang đợi, một chiếc $1234$ ki-lô-gam, một chiếc $1226$. Chiếc thứ nhất nặng hơn bao nhiêu? Máy ghi cả hai là $1230$, trừ đi, rồi hiện $0$. Hiệu đúng phải là $8$.

![Hình 6. Phép trừ bỏ đi những chữ số giống nhau. Phần còn lại thì đã mất từ trước.](figs/06-vi.svg)

Bản thân phép trừ chẳng có tội gì, vì $1230-1230$ đúng bằng $0$. Con số $8$ đã mất từ lúc hai chiếc bánh xe được ghi vào ô kính. Phép trừ chỉ dọn đi mọi thứ giống nhau và chắc chắn, để lộ ra phần còn lại. Người ta gọi đó là sự **triệt tiêu**. Sai $4$ thì nhỏ so với $1230$, nhưng so với hiệu đúng là $8$ thì lớn lắm.

Đôi khi có đường khác để đi. Với $101^2-100^2$, máy làm tròn $10201$ thành $10200$, trừ $10000$, rồi hiện $200$. Nhưng số ấy cũng là $(101-100)(101+100)=1\cdot201$, và tính theo cách này thì máy hiện đúng, chẳng mất gì.

## Chiếc bánh xe 996 ki-lô-gam

"Thế là nó tính sai rồi," bác Gilmirk nói và vỗ vỗ cỗ máy, vì lỗi có phải của nó đâu.

Giáo sư Abel gấp tờ báo lại. Ông hỏi: muốn cho kết quả đầu tiên, con số $1000$ sau khi cộng một hộp, là đúng thì bánh xe phải nặng bao nhiêu? Alice làm phép trừ. Bánh xe nặng $996$ ki-lô-gam thì máy đúng đến từng gam, vì $996+4=1000$. Mà có ai cân chiếc bánh xe kỹ đến thế đâu. Xưởng đúc viết số $1000$ lên đó bằng phấn, và cục phấn cũng khá to.

Sau một trăm hộp thì chuyện đã khác. Muốn kết quả ấy đúng, bánh xe chỉ được nặng $600$ ki-lô-gam, mà chẳng cục phấn nào to đến vậy.

Alice hà hơi lên ô cửa của buồng báo hiệu rồi lấy ngón tay viết lên đó một câu hỏi. Một câu trả lời sai với câu hỏi của mình, nhưng lại đúng hoàn toàn với câu hỏi ngay bên cạnh, thì sai đến mức nào?

## Con đường đã đi

![Hình 7. Đường đi của truyện, và con số mà mỗi chặng để lại.](figs/07-vi.svg)

Máy giữ ba chữ số, nên mỗi lần quay tay, kết quả lệch đi nhiều nhất nửa phần trăm. Một lần thì chẳng hại gì. Một trăm lần có thể giấu mất bốn trăm ki-lô-gam, cũng có thể chẳng mất gì, tùy thứ tự. Ô kính dài hơn thì những chuyện ấy vẫn xảy ra, chỉ muộn hơn và nhỏ hơn.

::: {.verse}
**Số bé vào trước**

| Số bé vào trước nhé,
| Lúc tổng còn chưa cao.
| Số to ngồi vào trước
| Thì số bé chen sao?
|
| Hai số gần như một,
| Trừ nhau, nhớ coi chừng:
| Chữ số chắc đi hết,
| Còn chữ số lừng khừng.
:::

## Bí mật toán học

> **Số dấu phẩy động.** Một số dấu phẩy động có một số lượng chữ số cố định và một thừa số cho biết dấu phẩy nằm ở đâu. $\operatorname{fl}(x)$ là số dấu phẩy động gần $x$ nhất. **Epsilon máy** $\varepsilon$ là khoảng cách từ $1$ đến số dấu phẩy động kế tiếp lớn hơn nó, còn $u=\varepsilon/2$ là **đơn vị làm tròn**.
>
> **Một phép tính.** Nếu $x$ và $y$ là các số dấu phẩy động và $\circ$ là một trong các phép $+,-,\times,/$ thì
>
> $$\operatorname{fl}(x\circ y)=(x\circ y)(1+\delta),\qquad\lvert\delta\rvert\le u,$$
>
> miễn là kết quả không quá lớn và không quá nhỏ đối với máy.
>
> **Nhiều phép tính.** Nếu $nu<1$ thì tích của $n$ thừa số như vậy bằng $1+\theta$ với $\lvert\theta\rvert\le\frac{nu}{1-nu}$. Với một tổng gồm $n$ tích, giá trị $\hat s$ mà máy tính ra thỏa mãn
>
> $$\lvert\hat s-s\rvert\le\frac{nu}{1-nu}\,\bigl(\lvert x_1y_1\rvert+\cdots+\lvert x_ny_n\rvert\bigr).$$

Chiếc mũ trên $\hat s$ có nghĩa là "theo như máy hiện", còn $s$ là tổng đúng $x_1y_1+\cdots+x_ny_n$. Số $\delta$ nhỏ là phần mà một lần quay tay làm mất đi hay thêm vào, còn $\theta$ là phần tích lại sau nhiều lần. Nếu các tích không triệt tiêu nhau thì ngoặc lớn chẳng lớn hơn $s$ bao nhiêu, và kết quả tốt. Nếu chúng triệt tiêu nhau thì ngoặc lớn hơn $s$ rất nhiều, và chặn trên này có thể chẳng còn giá trị gì.

Còn một cách đọc nữa. Hãy trao thừa số $1+\theta$ của mỗi tích cho số $y$ trong tích ấy. Khi đó $\hat s$ là tổng đúng hoàn toàn của những số $y$ đã xê dịch một chút. Chiếc bánh xe $996$ ki-lô-gam chính là như vậy.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Dấu phẩy động | Ba bánh số và một bánh nhỏ cho dấu phẩy | Chứa số khổng lồ và số tí hon trong cùng một ô kính |
| $\varepsilon$ và $u$ | Một cây thước, ghi những con số khác nhau | Biết một phép tính làm con số lệch đi nhiều nhất bao nhiêu |
| $1+\delta$ | Con dấu ở mỗi cửa | Lần theo sai số qua một tổng dài |
| Số nhỏ vào trước | Các hộp đi trước bánh xe | Bớt mất mát khi cộng các số dương |
| Triệt tiêu | Hai bánh xe cùng ghi 1230 | Biết một sai số cũ lộ ra ở đâu |

Máy tính điện tử có ô kính dài hơn. Nhưng để dự báo thời tiết hay tính một cây cầu, nó phải quay tay hàng triệu lần, nên ngày nào người ta cũng phải hỏi lại những câu hỏi này.

## Thử nghĩ xem

1. Mỗi hộp nặng $6$ ki-lô-gam chứ không phải $4$, và Oliver lại bắt đầu bằng chiếc bánh xe. Sau một trăm hộp, ô kính hiện bao nhiêu, và tổng đúng là bao nhiêu?
2. Một cỗ máy giữ hai chữ số. $\varepsilon$ và $u$ của nó bằng bao nhiêu? Nó hiện gì cho $\frac23\cdot3$, nếu nó tính $\frac23$ trước?
3. Một chương trình cần tính $1-0{,}998$, trong đó $0{,}998$ là một kết quả của cỗ máy ba chữ số. Phép trừ này không mất gì. Vậy mà sai số vẫn có thể lớn đến bao nhiêu phần trăm của hiệu mà máy hiện?

::: {.answers}
**Lời giải.** 1. $1006$ gần $1010$ hơn, rồi $1016$ thành $1020$, và cứ thế: mỗi hộp được tính là $10$. Ô kính hiện $2000$, còn tổng đúng là $1600$. Lần này máy hiện nhiều quá. 2. Sau $1$ là $1{,}1$, nên $\varepsilon=0{,}1$ và $u=0{,}05$. Máy ghi $\frac23$ là $0{,}67$. Ba lần số ấy là $2{,}01$, và máy hiện $2{,}0$. Hai sai số bù cho nhau, đó là nhờ may. 3. Số thật đứng sau $0{,}998$ có thể lệch đến $0{,}0005$, vì ở đó hai vạch cách nhau $0{,}001$. Máy hiện $0{,}002$, mà $0{,}0005$ là $25$ phần trăm của hiệu được hiện ấy.
:::

## Ghi chú lịch sử

**Chữ số có trước, máy có sau.** Tháng 5 năm 1946, Jim Wilkinson trở thành phụ tá của Alan Turing tại Phòng thí nghiệm Vật lý Quốc gia ở London, nơi người ta đang phác thảo một chiếc máy tính. Khi ấy ở đó chưa có chiếc máy nào, vậy mà ông vẫn viết sẵn các chương trình tính với dấu phẩy động. Pilot ACE, một bản nhỏ hơn của chiếc máy dự định, ra mắt công chúng năm 1950. Ông dành cả đời để phân tích sai số làm tròn, và ta sẽ gặp lại ông trong truyện sau.

*Nguồn: J. J. O'Connor và E. F. Robertson, James Hardy Wilkinson, MacTutor History of Mathematics, University of St Andrews.*

**Một chiếc máy thời đầu có dấu phẩy động.** Từ những năm 1930, Konrad Zuse chế tạo máy tính ở Đức, lúc đầu hoàn toàn bằng cơ khí, về sau dùng rơ-le. Chiếc Z3 năm 1941 có chừng 2600 rơ-le. Năm 1965, ông nhận Giải thưởng tưởng niệm Harry Goode. Lý do trao giải có nhắc đến việc ông dùng hệ nhị phân và số dấu phẩy động.

*Nguồn: J. J. O'Connor và E. F. Robertson, Konrad Zuse, MacTutor History of Mathematics, University of St Andrews.*

**Cái giá của làm tròn.** Nhà toán học Douglas Arnold có một trang dành cho sinh viên, kể những tai nạn do tính toán kém. Ngày 25 tháng 2 năm 1991, một dàn tên lửa Patriot ở Dharan không chặn được một quả rốc-két, và 28 người thiệt mạng. Theo trang này, nguyên nhân sâu xa là sai số làm tròn đã không được xử lý cẩn thận.

*Nguồn: D. N. Arnold, Some disasters attributable to bad numerical computing, University of Minnesota, 1998.*
