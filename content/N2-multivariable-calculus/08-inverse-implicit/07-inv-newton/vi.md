---
title: Lần đoán thứ ba
form: 2
quote: "Mười một năm trời chẳng ai hỏi đến tôi. Rồi họ mang xà beng tới, hóa ra là đi tìm người khác."
by: "Một cái thìa, dưới sàn bếp"
---

Đến tám giờ tối, Oliver đã cạy mười một thanh sàn trong bếp và tìm được một cái thìa.

Cậu bắt đầu ở góc tây nam, dưới gầm bàn, vì mong ở đó không ai thấy lỗ. Đến thanh thứ tư thì phải khiêng cái bàn sang bức tường bên kia. Alice ngồi trên chiếc ghế duy nhất còn có chỗ đứng vững, trong lòng cô bé là quả trứng, trên quả trứng là cuốn sách của nhà gỗ. Từ góc kê bàn, người ta đếm bước về đông và về bắc. "Hai bước dài theo đường thẳng," Alice đọc lại lần nữa, "và hai số ấy nhân với nhau thì bằng một." Mỗi bước dài của cô Sevlumma đúng một mét. Cô Sevlumma cầm sẵn cái vồ để đóng sàn lại như cũ, và xin hai đứa bớt đục đi cho.

Oliver dừng lại ngay tại chỗ, cách góc nhà hai bước về đông và một bước về bắc, tay vẫn cầm xà beng. Từ đó có tìm được chìa khóa mà không phải cạy hết những thanh nằm giữa chừng không?

## Hai đường phấn

Gọi $x$ là số bước về đông, $y$ là số bước về bắc. Theo định lý Pythagoras, cuốn sách nói rằng

$$x^2+y^2=4,\qquad x\,y=1.$$

Alice lấy phấn vẽ cả hai điều kiện lên sàn. Điều kiện thứ nhất là một phần đường tròn quanh góc nhà, điều kiện thứ hai là một đường cong chạy sát dần vào hai bức tường. Chúng cắt nhau, và chìa khóa phải ở chỗ ấy. Nhưng nét phấn của cô to bằng ngón tay, lại vẽ trên một cái sàn đầy lỗ, nên cô không dám tin.

![Hình 1. Phần tây nam của sàn bếp nhìn từ trên xuống, tính bằng bước một mét kể từ góc trước đây kê bàn. Hai điều kiện là hai đường cong. Oliver đứng ở (2; 1).](figs/01-vi.svg)

Ở chỗ Oliver đứng, điều kiện thứ nhất cho $2^2+1^2=5$, thừa $1$. Điều kiện thứ hai cho $2\cdot1=2$, cũng thừa $1$. Vậy là cậu đứng sai chỗ, và với từng điều kiện cậu đều biết mình sai bao nhiêu.

"Thế thì phải giải cả hai điều kiện cùng một lúc," cậu nói. Cậu thay $y=\frac1x$ vào điều kiện thứ nhất và được $x^4-4x^2+1=0$. Phương trình này kiên nhẫn thì giải được. Với ba số và ba điều kiện rắc rối hơn thì thường không còn cách ấy. Cái khó nằm ở chỗ các điều kiện đều cong. Nếu chúng thẳng thì sao?

## Nơi cả hai tấm ván chạm sàn

Phía trên mỗi chỗ của sàn, ta chấm một điểm ở độ cao $x^2+y^2-4$, đúng bằng phần sai của điều kiện thứ nhất tại đó. Các điểm ấy làm thành một tấm màn cong. Nó cắt sàn đúng theo nét phấn, còn phía trên chân Oliver thì nó cao $1$. Tại chỗ này ta đặt lên màn tấm ván phẳng của Chương 4. Độ dốc của ván là $2x=4$ về phía đông và $2y=2$ về phía bắc. Gần Oliver, ván gần như trùng với màn, mà ván chạm sàn ở đâu thì nói được ngay: theo một đường thẳng. Một bước gồm $h$ về đông và $k$ về bắc sẽ tới đường ấy nếu dọc bước đi ván hạ xuống $1$:

$$4h+2k=-1.$$

Điều kiện thứ hai có màn riêng là $xy-1$ và có ván riêng với độ dốc $y=1$ và $x=2$:

$$h+2k=-1.$$

Chỉ có một chỗ mà cả hai tấm ván cùng chạm sàn. Lấy dòng thứ nhất trừ dòng thứ hai, ta được $3h=0$. Do đó $h=0$ và $k=-\frac12$. Oliver phải đi nửa bước về nam, đến $(2;\ \frac12)$.

![Hình 2. Bên trái, nhìn từ bên cạnh: tấm màn của điều kiện thứ nhất dọc theo đường y = 1, và tấm ván đặt tại chỗ đoán. Dọc theo đường ấy, ván chạm sàn ở x = 1,75. Đó mới là một điểm của đường đứt nét xanh dương bên phải, chưa phải chỗ đoán tiếp theo. Bên phải, nhìn từ trên xuống: mỗi tấm ván chạm sàn theo một đường thẳng, hai đường ấy cắt nhau ở (2; 0,5).](figs/02-vi.svg)

Đây chưa phải chỗ giấu chìa khóa, vì ván không phải là màn. Ở chỗ mới, hai điều kiện cho $4{,}25$ và $1$. Điều kiện thứ hai đã đúng, điều kiện thứ nhất còn thừa $\frac14$. Cậu bèn làm lại y như thế, và vì đã đứng ở chỗ khác nên cậu đọc lại độ dốc:

$$4h+k=-\tfrac14,\qquad \tfrac12h+2k=0.$$

Từ đó $h=-\frac1{15}$, $k=\frac1{60}$, và lần đoán thứ ba là

$$\bigl(\tfrac{29}{15};\ \tfrac{31}{60}\bigr)\approx(1{,}9333;\ 0{,}5167).$$

Thay các điều kiện bằng những tấm ván của chúng, đi đến nơi mọi tấm ván cùng chạm sàn, rồi đặt ván mới ở đó: đấy là **phương pháp Newton**. Mỗi bước là một hệ phương trình nhỏ như ở Tập A1, vế trái là bảng độ dốc, vế phải là phần sai của các điều kiện.

## Sai số nhỏ đi nhanh đến đâu?

Trong truyện thứ ba, Alice cũng đi từng bước tới đích, nhưng dùng mãi một bảng. Khi ấy sau mỗi bước còn lại chừng một phần năm sai số. Cô đoán rằng bảng mới thì chắc khá hơn đôi chút, rồi viết hai cách cạnh nhau. Chỗ cắt nhau chính xác thì ở đây ta biết, vì tính được từ phương trình của Oliver: khoảng $(1{,}93185;\ 0{,}51764)$.

| Lần đoán | Sai số khi mỗi lần dùng bảng mới | Sai số khi dùng mãi bảng đầu tiên của Oliver |
|---|---|---|
| 1 | $487$ mm | $487$ mm |
| 2 | $70$ mm | $70$ mm |
| 3 | $1{,}8$ mm | $28$ mm |
| 4 | $0{,}0015$ mm | $11$ mm |
| 5 | khoảng $0{,}000\,000\,001$ mm | $4{,}6$ mm |

Với bảng cũ, mỗi lần còn lại gần một nửa sai số. Với bảng mới, lần đoán thứ tư đã lệch ít hơn bề dày một sợi tóc, còn lần thứ năm thì không ai vẽ nổi nữa. Ở đây sai số không còn giảm theo một tỉ lệ cố định.

![Hình 3. Cùng một cái đích dưới ba chiếc kính lúp. Trong mỗi khung, chấm cam là chỗ đoán trước, chấm xanh là chỗ đoán tiếp theo. Ba khung rộng 1,2 mét, 160 milimét và 4 milimét.](figs/03-vi.svg)

Muốn biết lý do, ta hỏi xem tấm ván bỏ sót điều gì. Giả sử đích nằm cách chỗ đoán $h$ về đông và $k$ về bắc. Từ chỗ đoán tới đích, hai điều kiện thay đổi đúng bằng

$$\begin{gathered}2x\,h+2y\,k+(h^2+k^2),\\ y\,h+x\,k+h\,k.\end{gathered}$$

Ở mỗi dòng, ván chỉ biết hai phần đầu. Cho nên chỗ đoán mới lệch đích chỉ vì $h^2+k^2$ và $hk$, mà trong đó sai số cũ được nhân với chính nó. Tính bằng mét, sai số $0{,}07$ có bình phương là $0{,}0049$, sai số $0{,}0018$ có bình phương là $0{,}000\,003$. Bảng lật ngược đổi những phần bỏ sót ấy thành khoảng cách trên sàn. Gần chỗ cắt nhau của ta, kết quả bằng khoảng một nửa *bình phương* của sai số cũ: một nửa của $0{,}000\,003$ mét chính là $0{,}0015$ mm trong bảng ở trên. Lời giải của Câu hỏi 3 cho biết một nửa ấy từ đâu ra.

![Hình 4. Số thứ nhất của mỗi lần đoán. Những chữ số đúng được tô màu: không, không, ba, sáu, mười ba.](figs/04-vi.svg)

Bình phương chỉ có ích khi sai số đã nhỏ. Bình phương của $3$ thì lớn hơn $3$. Vậy đây lại là một lời hứa chỉ có giá trị trong một lân cận, giống mọi lời hứa của chương này.

Nếu không biết đích thì làm sao biết mình sai bao nhiêu? Cứ nhìn bước kế tiếp. Từ lần đoán thứ ba đến lần thứ tư là $1{,}8$ mm, và đó cũng là sai số của lần thứ ba, chỉ chênh vài phần nghìn milimét. Ai chỉ cần tìm một thanh sàn thì dừng ở đó được rồi. Máy thu tín hiệu vệ tinh có thể tìm vị trí của mình theo cách này. Mỗi vệ tinh trong bốn vệ tinh cho một điều kiện. Bốn số chưa biết gồm ba số cho vị trí và một số cho chiếc đồng hồ của chính máy.

## Cái thìa thứ hai

Họ cạy thanh sàn ở chỗ đoán thứ ba. Bên dưới lại là một cái thìa.

Oliver bảo rằng cái thìa trước cậu tìm ra mà chẳng cần bảng nào. Alice tính lại từ đầu và không thấy sai ở đâu. Rồi cô đọc lại cuốn sách, và thì ra nó viết rành rành: số bước về đông *nhân với* số bước về bắc. Đổi chỗ hai số cho nhau, cả hai điều kiện vẫn đúng. Vậy $(0{,}518;\ 1{,}932)$ cũng là một chỗ cắt nhau. Thêm dấu trừ vào thì được hai chỗ nữa, nhưng chúng nằm bên kia bức tường. Chìa khóa ở dưới thanh sàn phía bắc.

Xuất phát từ chỗ khác thì có tới được đó không? Alice thử xem. Cô muốn đi tiếp từ $(1;\ 1)$ mà không đi được. Ở đó hai điều kiện sai $-2$ và $0$, và hai tấm ván đòi

$$2h+2k=2,\qquad h+k=0.$$

Đó là hai đường thẳng song song. Chẳng bước nào thỏa mãn cả hai, vì bảng độ dốc có định thức $2(x^2-y^2)$, và định thức ấy bằng $0$ trên suốt đường thẳng $x=y$. Ngay sát đường này thì có bước, nhưng là một bước nhảy rất xa. Từ $(1;\ 0{,}9)$ nó dẫn tới khoảng $(6{,}3;\ -3{,}8)$, xuyên qua tường ra tận ngoài đồng cỏ. Từ đó còn phải đi sáu bước nữa mới tới thanh sàn có cái thìa.

![Hình 5. Bên trái: tại (1; 1), hai tấm ván chạm sàn theo hai đường song song, nên không có bước nào. Bên phải: nếu đường tròn nhỏ đến mức chỉ chạm đường kia thì định thức bằng 0 ngay tại đích.](figs/05-vi.svg)

Tệ hơn là khi định thức bằng $0$ ngay tại đích. Giả sử sách viết $x^2+y^2=2$ thay cho $4$. Khi ấy hai đường phấn chỉ chạm nhau, ở $(1;\ 1)$. Xuất phát từ $(2;\ 1)$, các sai số tính bằng bước là $1$; $0{,}37$; $0{,}18$; $0{,}088$; $0{,}044$. Phương pháp vẫn tới đích, nhưng mỗi bước chỉ giảm được một nửa sai số. Gần cái đích này, định thức cũng chỉ nhỏ cỡ sai số $e$. Vì vậy các độ dốc trong bảng lật ngược lớn cỡ $\frac1e$, và từ phần bỏ sót cỡ $e^2$ nó cho ra một phần cố định của $e$, ở đây là một nửa.

## Ba lọ mứt trên bản đồ

Từ $(0{,}2;\ 1{,}2)$, phương pháp đi tới thanh sàn có chìa khóa. "Tất nhiên rồi," Oliver nói. "Xuất phát ở đâu thì tới cái gần nhất ở đó." Trên cái sàn này thì cậu nói đúng, và Câu hỏi 3 cho biết vì sao.

Giáo sư Abel hỏi nếu có ba cái đích thì có còn như vậy không, rồi ông viết hai điều kiện khác lên tờ giấy gói bánh mì:

$$x^3-3xy^2=1,\qquad 3x^2y-y^3=0.$$

Chúng chỉ cùng đúng ở ba chỗ, đều cách điểm giữa một khoảng bằng $1$: $A=(1;\ 0)$, $B\approx(-0{,}5;\ 0{,}87)$ và $C\approx(-0{,}5;\ -0{,}87)$. Cô Sevlumma đặt lên mỗi chỗ một lọ mứt. Oliver chọn xuất phát ở $(0{,}3;\ 0{,}5)$. Lọ gần nhất là $A$, còn $B$ chỉ xa hơn một chút. Cậu tính các bước hai lần, và cả hai lần đều được thế này:

| Lần đoán | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| $x$ | $0{,}3$ | $-0{,}26$ | $-0{,}75$ | $-0{,}57$ | $-0{,}51$ |
| $y$ | $0{,}5$ | $-0{,}53$ | $-1{,}11$ | $-0{,}91$ | $-0{,}87$ |

Cậu đã tới $C$, lọ xa nhất trong ba lọ. Cô Sevlumma bèn lấy ra ba cây bút chì màu. Cô muốn tô mỗi chỗ xuất phát bằng màu của lọ mứt mà nó dẫn tới, và cô nghĩ mình chỉ cần kẻ ba đường biên thẳng.

![Hình 6. Mỗi ô vuông nhỏ mang màu của lọ mứt mà các bước xuất phát từ giữa ô dẫn tới. Vòng nhỏ đánh dấu chỗ xuất phát (0,3; 0,5) của Oliver.](figs/06-vi.svg)

Quanh mỗi lọ có một vùng yên ổn: đó là lân cận của lời hứa. Giữa các vùng ấy là những chuỗi đảo, và giữa các đảo lại có những đảo nhỏ hơn. Người ta chứng minh được rằng trên đường biên này không có chỗ nào chỉ có hai màu gặp nhau. Hễ hai màu gặp nhau ở đâu thì màu thứ ba cũng có mặt ở đó. Điều này ta tạm tin. Cô Sevlumma ngắm hồi lâu rồi cất cây thước đi.

## Con đường đã đi

![Hình 7. Sơ đồ sàn bếp, nay được treo cạnh tủ thức ăn. Có hai thanh sàn hợp với lời trong sách, và đường thẳng x = y ngăn cách những chỗ xuất phát dẫn tới mỗi thanh.](figs/07-vi.svg)

::: {.verse}
**Cái thìa**

| Đoán đầu trật nửa bước chân,
| Bắc hai tấm ván, tìm phần chạm sàn.
| Hai đường cắt ở giữa gian,
| Tới ngay chỗ ấy, đoán sang lần nhì.
|
| Lần ba cạy ván, thấy gì?
| Chỉ thìa nằm đó, chìa đi đâu rồi.
| Tính đi tính lại một hồi:
| Sách kia vốn nói cả đôi thanh sàn.
:::

Đến mười giờ rưỡi, bốn người với hai cái thìa đã ăn hết quả trứng.

Sáng mai, trời vừa sáng là cô Sevlumma lên đường. Cô bày lên bàn những thứ cô không muốn mang theo: một tấm bản đồ bị ai đó vò nhàu, một tờ giấy, và chiếc gương nhỏ cô vẫn dùng để nhìn qua góc tường. Cô bảo rằng với mỗi thứ ấy, người ta có thể lạc mất đường về rồi tìm lại được. Bạn có muốn thử trước khi ta mở cánh cửa tiếp theo không?

## Bí mật toán học

> **Phương pháp Newton:** cho $F$ thuộc lớp $C^1$ từ một tập mở của $\mathbb R^n$ vào $\mathbb R^n$. Từ chỗ đoán $x_k$ với $\det DF(x_k)\ne0$, ta đi tới
> $$x_{k+1}=x_k+s,\qquad DF(x_k)\,s=-F(x_k).$$
>
> **Sai số được bình phương:** cho $F(p)=0$. Trong một hình cầu đóng tâm $p$ bán kính $r$, giả sử $DF(x)$ khả nghịch với $\lVert DF(x)^{-1}\rVert\le\beta$, và $\lVert DF(x)-DF(y)\rVert\le\gamma\,\lVert x-y\rVert$. Đặt $K=\beta\gamma$. Nếu chỗ đoán đầu tiên cách $p$ không quá $r$ và không quá $\frac1{2K}$ thì mọi chỗ đoán đều ở lại trong hình cầu, và
> $$\lVert x_{k+1}-p\rVert\le K\,\lVert x_k-p\rVert^2.$$

Ở đây $F$ gom $n$ điều kiện lại, mỗi điều kiện viết sao cho nó cần bằng $0$, và $DF(x)$ là ma trận Jacobi, tức bảng độ dốc tại $x$. Ký hiệu $\lVert\cdot\rVert$ gọi là chuẩn: với mũi tên, đó là độ dài, với ma trận, đó là hệ số lớn nhất mà ma trận có thể kéo dài một mũi tên. Số $\beta$ chặn bảng lật ngược, còn $\gamma$ cho biết độ dốc thay đổi nhanh đến đâu.

Lý do như sau. Gọi $e$ là khoảng cách từ $x_k$ đến $p$. Trên đoạn đường giữa hai điểm, độ dốc khác độ dốc của ván không quá $\gamma e$. Theo bất đẳng thức giá trị trung bình ở Chương 5, tại $p$ các điều kiện khác các tấm ván của chúng không quá $\gamma e\cdot e$. Bảng lật ngược biến phần khác ấy thành không quá $\beta\gamma e^2=Ke^2$. Và nếu $e\le\frac1{2K}$ thì số này không quá $\frac e2$, nên chỗ đoán tiếp theo vẫn nằm trong hình cầu.

Trong thực tế hiếm khi ta biết $K$ hay $p$. Khi đó định lý không chỉ ra phải xuất phát ở đâu. Nó nói ta sẽ thấy gì một khi chỗ xuất phát đã tốt.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Phương pháp Newton | Hai tấm ván trên hai tấm màn, và nơi cả hai cùng chạm sàn | Giải những điều kiện cong nhờ những điều kiện thẳng (tuyến tính) |
| Sai số được bình phương | Ba chiếc kính lúp, lần nào cũng thấy cùng một hình | Có nhiều chữ số đúng sau ít bước |
| Định thức bằng $0$ | Hai đường song song trên sàn | Biết vì sao không có bước, hoặc bước nhảy quá xa |
| Chỗ xuất phát quyết định | Ba màu với những hòn đảo | Kiểm tra xem mình đã tìm được nghiệm nào |

## Thử nghĩ xem

1. Cô Sevlumma xuất phát ở $(1;\ 0)$. Bước đầu tiên dẫn cô tới đâu? Cuối cùng cô sẽ cạy thanh sàn nào?
2. Giả sử cả hai điều kiện đều thẳng, chẳng hạn $x+y=3$ và $x-y=1$. Từ một chỗ xuất phát bất kỳ, phương pháp Newton cần mấy bước?
3. Đặt $u=x+y$ và $v=x-y$. Hãy chứng tỏ rằng hai điều kiện trong sách nói $u^2=6$ và $v^2=2$. Với $u^2=6$, phương pháp Newton đi từ $u$ đến $\frac12\bigl(u+\frac6u\bigr)$. Vì sao từ đó suy ra rằng trên sàn bếp, mọi chỗ xuất phát có $u$ và $v$ khác $0$ đều dẫn tới nghiệm gần nhất?

::: {.answers}
**Lời giải.** 1. Ở đó hai điều kiện sai $1-4=-3$ và $0-1=-1$, bảng độ dốc có các hàng $(2;\ 0)$ và $(0;\ 1)$. Do đó $2h=3$ và $k=1$, bước đầu dẫn tới $(2{,}5;\ 1)$. Tiếp theo là khoảng $(2{,}012;\ 0{,}595)$, rồi tới thanh sàn có cái thìa. 2. Một bước. Mỗi điều kiện chính là tấm ván của nó, nên không có gì bị bỏ sót. Bước duy nhất ấy là nghiệm của hệ phương trình. 3. Ta có $u^2=(x^2+y^2)+2xy=4+2=6$ và $v^2=4-2=2$. Ván của tổng hai điều kiện là tổng hai tấm ván, nên phương pháp có thể làm riêng với $u$ và với $v$. Số $u$ mới cùng dấu với số cũ, vì $u$ và $\frac6u$ cùng dấu, và với $v$ cũng thế. Vậy không ai vượt qua các đường $u=0$ và $v=0$. Hai đường này chia mặt phẳng thành bốn phần, mỗi phần có một nghiệm, và bốn nghiệm là ảnh gương của nhau qua chúng. Cho nên nghiệm nằm trong phần của mình là nghiệm gần nhất. Con số một nửa trong truyện cũng từ đây mà ra. Nếu $v$ sai $e$ thì $v$ mới sai $\frac{e^2}{2v}$, và gần chỗ cắt nhau $2v\approx2\sqrt2$. Với $u$ thì ta chia cho số lớn hơn là $2\sqrt6$, nên sau vài bước chỉ còn $v$ là đáng kể. Khi ấy khoảng cách $d$ trên sàn ứng với $e=\sqrt2\,d$, và khoảng cách mới bằng khoảng $\frac{2d^2}{2\sqrt2}:\sqrt2=\frac{d^2}2$.
:::

## Ghi chú lịch sử

**Một bài toán gửi từ Cambridge.** Ngày 3 tháng 3 năm 1879, Arthur Cayley viết xong một trang cho tờ American Journal of Mathematics mới ra đời. Theo ông, các bước của Newton cũng có thể đi bằng những điểm của mặt phẳng. Khi đó phải có những vùng: ai xuất phát trong vùng này thì tới điểm $A$, trong vùng khác thì tới điểm $B$, và cứ thế. Với hai cái đích, ông đã biết các vùng ấy. Chúng là hai phía của một đường thẳng. Trường hợp kế tiếp, với ba cái đích, thì ông viết là "có vẻ khá khó". Bài của ông dừng ở đó, và ông chưa từng thấy tấm bản đồ. Bản đồ ở Hình 6 của chúng ta có $14\,400$ ô vuông nhỏ, và máy tính đã đi thử từ giữa từng ô.

*Nguồn: A. Cayley, Desiderata and Suggestions No. 3: The Newton-Fourier Imaginary Problem, American Journal of Mathematics 2 (1879), tr. 97.*
