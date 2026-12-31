---
title: Ba khúc củi cho bếp lò
form: 2
quote: "Người ta chỉ nhờ tôi giữ nồi súp cho ấm. Còn mấy hạt đậu lăng rơi quanh chân tôi thì ai nhặt?"
by: "Cái bếp lò trong gác diều"
---

Cuối mùa đông, bếp lò trong gác diều vẫn cứ mỗi giờ đòi một khúc củi. Chín giờ tối, tiếng cồng vang lên thì cô bé Alice và cậu Oliver về nhà. Hôm ấy cạnh bếp còn ba khúc. Trên bàn tròn có cọng rơm rút từ cái chổi, hai dải giấy và 36 tấm thẻ. Một cọng rơm thì không chịu nổi nhiều thí nghiệm, mà cái chổi còn cần những cọng kia, nên bác thợ diều đặt một gói mì Ý khô (spaghetti) vào chỗ ấy.

"Mỗi khúc củi một thứ," bác nói. "Làm không kịp thì bếp tắt, và hai cháu sẽ phải quàng khăn mà nghĩ."

Bạn không cần có gác diều. Một gian bếp là đủ, và ở đây không có gì nóng hơn nồi súp.

![Hình 1. Ba khúc củi, ba thứ trên bàn tròn, và một con mèo đã chọn được chỗ gần bếp lò.](figs/01-vi.svg)

## Phòng thí nghiệm

### Thí nghiệm thứ nhất: sợi mì trên nắp nồi

Bạn cần một cái nắp tròn, một cây thước, một cái chai, một hạt đậu lăng và một nắm mì Ý khô. Sợi mì phải dài hơn bề ngang của nắp. Đặt mì ngang nắp theo ba cách của câu chuyện thứ sáu:

1. **Mép:** xoay chai hai lần, đánh dấu hai điểm trên mép, rồi đặt sợi mì qua cả hai.
2. **Thước:** xoay chai một lần, đặt thước từ tâm theo hướng ấy, nhắm mắt chọn một chỗ trên thước. Đặt sợi mì vuông góc ở đó. (Tay người chọn không thật đều. Tốt hơn là viết các số trên thước ra những mẩu giấy, bỏ vào bát rồi rút.)
3. **Đậu lăng:** thả hạt đậu cho đến khi nó nằm lại trên nắp. Nó đánh dấu điểm giữa của dây cung, tức là phần sợi mì nằm trên nắp.

Trong câu chuyện, ta hỏi xác suất để dây cung là dài. Bây giờ hãy đo. Mỗi cách đặt hai mươi lần rồi lấy trung bình của các độ dài. *Tính trung bình, cách nào cho dây cung dài nhất, cách nào ngắn nhất?* Viết điều bạn đoán ra giấy trước đã. Nếu đọc trên màn hình, bạn có một chiếc máy ở dưới đây, nó cũng hỏi bạn đoán rồi mới thả. Đọc trên giấy thì chỉ cần cái nắp.

::: {.play #straw-ways}
![Hình 2. Một cái nắp với cây thước, hạt đậu lăng và một sợi mì. Tính trung bình, dây cung dài bao nhiêu?](figs/02-vi.svg)

Làm trên giấy: lấy bán kính bằng 1. Ở cách tâm một khoảng $r$, dây cung dài $2\sqrt{1-r^2}$. Với cây thước, trung bình là diện tích dưới đường cong này từ 0 đến 1. Với hạt đậu, khoảng cách có hàm mật độ $2r$. Với mép, lấy góc $\alpha$ của câu chuyện thứ sáu, giữa dây cung và đường nối đến tâm. Góc này phân phối đều từ 0 đến góc vuông, nửa dây cung dài $\cos\alpha$, nên cả dây cung dài $2\cos\alpha$.
:::

### Thí nghiệm thứ hai: hai con xúc xắc đánh số lạ

Trong lúc khúc củi thứ hai cháy, Oliver tìm thấy trong ngăn kéo hai con xúc xắc mà ai đó đã đánh số rất lạ. Con thứ nhất có 1, 2, 2, 3, 3, 4 trên sáu mặt, con thứ hai có 1, 3, 4, 5, 6, 8. Bạn có thể tự làm bằng hai viên đường và một cây bút chì.

Tổng nào hay gặp nhất, và nó ra trong bao nhiêu trường hợp trong 36? Khoan gieo, hãy lấy hai dải giấy như ở câu chuyện thứ tư. Mỗi dải có một ô cho mỗi số từ 1 đến 8, trong ô ghi số mặt mang số ấy.

| Số | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| dải thứ nhất | 1 | 2 | 2 | 1 | 0 | 0 | 0 | 0 |
| dải thứ hai | 1 | 0 | 1 | 1 | 1 | 1 | 0 | 1 |

Quay ngược dải thứ hai rồi trượt nó dọc theo dải thứ nhất. Hai ô nào nằm trên dưới nhau thì nhân, xong cộng các tích lại. Hình 3 cho thấy vị trí của tổng 5. Làm như thế với mọi tổng từ 2 đến 12.

![Hình 3. Hai dải ở vị trí của tổng 5. Nằm trên dưới nhau là 1 và 4, 2 và 3, 3 và 2, 4 và 1.](figs/03-vi.svg)

Mười một con số này bạn đã gặp rồi. *Ở đâu?* Nếu một người bạn ngồi sau quyển sách, gieo hai con này, hoặc hai con xúc xắc thường, và chỉ đọc to cái tổng, bạn có tìm ra đó là cặp nào không? Còn nếu bạn ấy nói thêm hai con có ra cùng một số hay không?

### Thí nghiệm thứ ba: ba mươi sáu tấm thẻ

Khúc củi cuối cùng dành cho các tấm thẻ. Mỗi tấm thẻ là một con diều. Trên thẻ ghi độ dạt, là trái, giữa hay phải, và độ cao, là thấp hay cao. Mỗi kiểu dạt có 12 thẻ, và trong 36 thẻ có 12 thẻ thấp. Vẽ sáu ô rồi xếp thẻ như sau:

| | trái | giữa | phải |
|---|---:|---:|---:|
| cao | 10 | 8 | 6 |
| thấp | 2 | 4 | 6 |

Nhắm mắt rút một thẻ. Cho $X$ bằng $-1$, $0$ hoặc $1$ khi thẻ ở trái, giữa, phải, và cho $Y$ bằng 0 khi thấp, bằng 1 khi cao. Kỳ vọng của $X$ là 0, nên hiệp phương sai là kỳ vọng của $XY$. Chỉ những con diều cao ở bên trái và bên phải được tính, và ở đây ta có $\frac{6-10}{36}=-\frac4{36}$.

Bây giờ hãy đổi chỗ. Một con diều thấp và một con diều cao ở hai cột khác nhau đổi cột cho nhau. Đó là phép đổi ở bốn ô như trong câu chuyện thứ hai: bốn ô thay đổi một đơn vị, còn mép giữ nguyên. *Hãy tìm một bảng có hiệp phương sai 0 mà $X$ và $Y$ không độc lập. Rồi tìm một bảng khác nữa. Có bao nhiêu bảng như thế?* Và hiệp phương sai lớn nhất có thể là bao nhiêu?

::: {.play #kite-trade}
![Hình 4. Ba mươi sáu tấm thẻ lúc đầu: có 2, 4 và 6 thẻ thấp. Hai mũi tên là một lần đổi: một con diều thấp đi từ cột trái sang cột giữa, một con diều cao đi ngược lại.](figs/04-vi.svg)

Làm trên giấy: xếp 36 mẩu giấy, 12 mẩu có dấu nhân là diều thấp. Các nút trên màn hình chỉ đổi giữa hai cột kề nhau, nên muốn đổi giữa trái và phải thì ở đó phải làm hai bước. Gọi số thẻ thấp ở bên trái, ở giữa và bên phải là $a$, $b$ và $c$. Khi đó $a+b+c=12$, và hiệp phương sai là $\frac{(12-c)-(12-a)}{36}=\frac{a-c}{36}$. Muốn độc lập thì cột nào cũng phải có cùng một tỉ lệ thẻ thấp.
:::

## Câu đố

1. Trong tất cả các con diều, $\frac3{10}$ bay cao và $\frac4{10}$ kéo mạnh. Nhắm mắt lấy một con diều, xác suất để nó vừa bay cao vừa kéo mạnh nằm giữa hai giới hạn nào? Nếu hai biến cố độc lập thì xác suất ấy là bao nhiêu?
2. Một hạt đậu lăng rơi xuống bàn tròn bán kính 1, mọi chỗ trên mặt bàn đều có cơ hội như nhau. Gọi $X$ và $Y$ là khoảng cách từ tâm về phía đông và về phía bắc, về phía tây và phía nam thì mang dấu trừ. Hai số ấy có độc lập không? Hiệp phương sai là bao nhiêu?
3. Hai người bạn hẹn gặp nhau trên cầu tàu. Mỗi người đến vào một lúc nào đó giữa sáu giờ và bảy giờ, phân phối đều và độc lập với người kia, rồi chờ mười lăm phút. Xác suất để họ gặp nhau là bao nhiêu?
4. Cắt hai sợi dây độc lập với nhau, mỗi sợi có độ dài phân phối đều từ 0 đến 1. Hàm mật độ của độ dài sợi dài hơn là gì, và kỳ vọng của nó là bao nhiêu?
5. $X$ có phương sai 4, $Y$ có phương sai 9, còn $X+Y$ có phương sai 19. Tìm hiệp phương sai, hệ số tương quan và phương sai của $X-Y$.
6. Gieo một con xúc xắc 36 lần. Gọi $S$ là số lần ra mặt sáu và $T$ là số lần ra mặt một. Hiệp phương sai của chúng dương hay âm? Hãy tìm nó mà không lập bảng. (Số lần ra mặt một hoặc mặt sáu là $S+T$.)
7. Ở câu chuyện thứ sáu, diều đáp xuống quanh một cái cọc. Sai số về phía đông và sai số về phía bắc độc lập và chuẩn tắc, tính bằng bước. Đường tròn quanh cọc phải lớn bao nhiêu để một con diều đáp vào trong với xác suất $\frac12$?
8. Ở câu chuyện thứ bảy, chiều cao của cha và của con có phân phối chuẩn hai chiều, cả hai có trung bình 175 và độ lệch chuẩn 7 xentimét, hệ số tương quan là $\frac12$. Một người cha cao 168 xentimét. Nên đoán con trai ông cao bao nhiêu, và xác suất để người con cao hơn cha là bao nhiêu?
9. $X$ và $Y$ độc lập và chuẩn tắc. $X+Y$ và $X-Y$ có độc lập không? (Với hai con xúc xắc thì không: nếu tổng là 12 thì hiệu là 0.)

::: {.answers}
**Lời giải.**

1. Từ 0 đến $\frac3{10}$. Có thể bằng 0 vì $\frac3{10}+\frac4{10}$ nhỏ hơn 1, và không thể lớn hơn số nhỏ trong hai số. Nếu độc lập thì đó là $\frac{12}{100}$.
2. Không độc lập. Xác suất để $X>0{,}8$ là số dương, xác suất để $Y>0{,}8$ cũng thế. Cả hai cùng xảy ra thì điểm nằm ngoài bàn, nên xác suất của cả hai là 0 chứ không phải là tích. Hiệp phương sai là 0: mỗi chỗ có một chỗ đối xứng với $-x$ thay cho $x$, và các tích triệt tiêu nhau.
3. Vẽ hai thời điểm thành một điểm trong hình vuông cạnh 1. Họ lỡ nhau trong hai tam giác vuông có cạnh góc vuông $\frac34$, ghép lại thành một hình vuông diện tích $\frac9{16}$. Vậy họ gặp nhau với xác suất $\frac7{16}$.
4. Sợi dài hơn không quá $x$ khi cả hai sợi đều không quá $x$, tức là với xác suất $x^2$. Hàm mật độ là $2x$, và kỳ vọng là $\int_0^1x\cdot2x\,dx=\frac23$.
5. $19=4+9+2\operatorname{Cov}(X;\,Y)$, nên hiệp phương sai là 3. Hệ số tương quan là $\frac3{2\cdot3}=\frac12$, và phương sai của $X-Y$ là $4+9-6=7$.
6. Âm, vì lần gieo nào ra mặt sáu thì không thể ra mặt một. $S+T$ có phân phối nhị thức với 36 phép thử và xác suất $\frac13$, nên phương sai là $36\cdot\frac13\cdot\frac23=8$. $S$ và $T$ mỗi số có phương sai $36\cdot\frac16\cdot\frac56=5$. Từ $8=5+5+2\operatorname{Cov}(S;\,T)$ ta được $-1$.
7. Từ $1-e^{-r^2/2}=\frac12$ suy ra $e^{r^2/2}=2$. Số mũ để $e$ lũy thừa lên thành 2 gọi là $\ln2$, khoảng $0{,}69$. Vậy $r=\sqrt{2\ln2}\approx1{,}18$ bước.
8. Người cha thấp hơn trung bình 7, nên ta đoán người con thấp hơn trung bình $3{,}5$, tức là $171{,}5$ xentimét. Độ lệch chuẩn quanh mức ấy là $7\sqrt{1-\frac14}\approx6{,}06$, và 168 nằm thấp hơn $\frac{3{,}5}{6{,}06}\approx0{,}58$ lần độ lệch chuẩn. Vậy người con cao hơn cha với xác suất $0{,}72$.
9. Có. Đặt $u=x+y$ và $v=x-y$ thì $x^2+y^2=\frac{u^2+v^2}2$. Hình vuông cạnh 1 theo $x$ và $y$ trở thành hình vuông cạnh $\sqrt2$ theo $u$ và $v$, dựng trên một đỉnh. Diện tích nào cũng lớn gấp đôi, nên độ dày phải chia cho 2, và hàm mật độ là $\frac1{4\pi}e^{-u^2/4}e^{-v^2/4}$, tích của một phần chỉ có $u$ và một phần chỉ có $v$.

*Sợi mì.* Cây thước cho dây cung dài nhất, trung bình $\frac\pi2\approx1{,}57$ bán kính: diện tích dưới đường $2\sqrt{1-r^2}$ là nửa hình tròn. Hạt đậu cho $\int_0^12\sqrt{1-r^2}\cdot2r\,dr=\frac43\approx1{,}33$, còn mép cho $2\cdot\frac2\pi\approx1{,}27$. Trên cái nắp bán kính 10 xentimét, đó là $15{,}7$, $13{,}3$ và $12{,}7$ xentimét. Trong một buổi tối do máy tính chơi thay, mỗi cách hai mươi lần, kết quả là $15{,}1$, $13{,}6$ và $10{,}7$. Hạt đậu và mép gần nhau đến mức cứ khoảng ba buổi tối lại có một buổi chúng đổi thứ tự cho nhau.

*Hai con xúc xắc lạ.* Tổng hay gặp nhất là 7, trong 6 trường hợp trên 36. Các tổng từ 2 đến 12 ra 1, 2, 3, 4, 5, 6, 5, 4, 3, 2, 1 lần, đúng như với hai con xúc xắc thường. Vậy chỉ nghe các tổng thì không bao giờ biết đó là cặp nào, dù bạn ấy gieo bao nhiêu lần. Nhưng hai con thường ra cùng một số trong 6 trường hợp trên 36, còn hai con lạ chỉ có 4: một lần 1 và 1, hai lần 3 và 3, một lần 4 và 4. Hai cặp khác nhau vẫn có thể có cùng một phân phối của tổng.

*Các tấm thẻ.* Hiệp phương sai bằng 0 khi $a=c$. Khi ấy hàng thấp là

$$\begin{gathered}(0;\,12;\,0),\ (1;\,10;\,1),\ (2;\,8;\,2),\ (3;\,6;\,3),\\(4;\,4;\,4),\ (5;\,2;\,5),\ (6;\,0;\,6).\end{gathered}$$

Chỉ có $(4;\,4;\,4)$ là độc lập, nên có sáu bảng thuộc loại ta tìm. Ở bảng thứ nhất, diều ở giữa đều thấp và diều hai bên đều cao, giống những con diều bên cầu tàu trong câu chuyện thứ năm. Hiệp phương sai lớn nhất khi cả 12 con diều thấp nằm bên trái. Khi đó nó là $\frac{12}{36}=\frac13$.
:::

## Sổ tay của cả chương

Trong lúc khúc củi cuối cháy dần, Alice chép cả chương vào một trang.

| Câu chuyện | Câu hỏi | Viết ra cái gì | Được cái gì | Coi chừng |
|---|---|---|---|---|
| Một con diều, hai con số | Hai danh sách không biết điều gì? | Cặp $(X;\ Y)$ và bảng của cặp | Xác suất cho mỗi vùng | Hai danh sách chưa thành một bảng |
| Tổng ở mép bảng | Chỉ nhìn một con số thì còn lại gì? | $f_X(x)=\int f(x;\,y)\,dy$ | Các phân phối biên | Nhiều bảng có cùng mép |
| Khi cái bảng là một tích | Khi nào được nhân? | $f(x;\,y)=f_X(x)f_Y(y)$ | Sự độc lập | Một ô khớp thì chưa đủ |
| Cộng hai ngọn gió | Cái móc chịu bao nhiêu? | $\int f_X(x)f_Y(s-x)\,dx$ | Phân phối của tổng | Chỉ khi hai số độc lập |
| Cùng lên cùng xuống | Hai thứ đi cùng nhau đến mức nào? | $\operatorname{Cov}(X;\,Y)$ và $\rho$ | Phương sai của tổng | Bằng 0 chưa phải là độc lập |
| Cọng rơm trên bàn tròn | Chọn bằng cách nào? | $f\cdot\lvert J\rvert$ | Con số mới cho cùng một điểm | Độ dày không phải là xác suất |
| Cha cao, con bớt cao | Số này nói gì về số kia? | $y=\rho x$, đơn vị là độ lệch chuẩn | Đường thẳng tốt nhất | Nó ít dốc hơn Oliver nghĩ |

::: {.verse}
**Hai ngọn gió trên một sợi dây**

| Gió đồi, gió biển hai nơi,
| Cùng rung một sợi giữa trời chiều nay.
| Số kia hỏi chuyện số này,
| Có khi được nửa, có ngày lặng thinh.
| Số không đứng đó một mình,
| Chớ tin là chẳng có tình với nhau.
:::

## Cánh cửa tiếp theo

Tiếng cồng vang lên, và bếp lò được phép tắt. Đường về nhà đi ngang qua vườn cây ăn quả. Giữa những hàng cây vẫn còn ánh đèn. Người làm vườn đứng trên thang, nhìn một cành đầy nụ, rồi nhìn xuống chồng giỏ không dưới gốc.

"Đến mùa thu thì cần bao nhiêu giỏ ạ?" Oliver hỏi.

Nụ hoa nói được đôi điều về những quả táo, nhưng không nói hết. Ai mới chỉ nhìn thấy nụ thì đoán thế nào là tốt nhất?

![Hình 5. Vườn cây buổi tối. Trên cành có nụ, dưới gốc có những chiếc giỏ không.](figs/05-vi.svg)
