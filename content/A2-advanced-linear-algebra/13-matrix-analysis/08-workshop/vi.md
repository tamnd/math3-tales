---
title: Cả căn phòng trên một cái bàn bếp
form: 2
quote: "Đáng lẽ tối nay tôi là bữa tối. Giờ tôi là một đường thẳng."
by: "Một sợi mì Ý chưa luộc"
---

Giáo sư Abel có một cái bàn bếp, nhưng ít ai từng nhìn thấy nó, vì lúc nào nó cũng nằm dưới đống sách. Để dọn chỗ cho tối nay, giáo sư đã bê hết sách bỏ vào bồn tắm. Ông bảo để đấy rất an toàn, miễn là đừng ai mở vòi nước.

Bà Dunmirra theo mọi người đi thang máy lên mặt đất, lần đầu tiên sau chín năm. Bà muốn xem căn phòng có tiếng vọng đem về nhà có được không. Bà ngồi xuống cạnh ấm nước, nhắm mắt nghe một lúc rồi nói bốn phút nữa thì sôi, và đúng bốn phút sau nước sôi thật. Trên bàn có một gói mì Ý, một cây thước chia đến milimét, giấy kẻ ô, một cây bút chì, sáu mẩu giấy nhỏ, một túi đậu khô, một con xúc xắc và hai đồng xu. Cô bé Alice lấy trong túi ra ba lá bài. Con mèo Euclid lấy một sợi mì, để dùng vào việc riêng.

Ba thí nghiệm dưới đây chỉ cần có thế. Có vài chỗ bạn phải đoán trước rồi hãy đọc tiếp. Lời giải nằm ở cuối phần câu đố.

![Hình 1. Đồ dùng cho ba thí nghiệm: hai sợi mì, cây thước, giấy kẻ ô, bút chì, ba lá bài, sáu mẩu giấy, đậu khô, một con xúc xắc và hai đồng xu.](figs/01-vi.svg)

## Phòng thí nghiệm

### Thí nghiệm thứ nhất: cú đẩy vang nhất

Đây là trò chơi cho hai người, cần giấy kẻ ô và bút chì. Bà Dunmirra viết một tấm biển mới lên mặt sau một chiếc phong bì. Tấm biển nhận một cú đẩy, tức là một cặp số, và trả lại một cặp số khác:

$$A=\begin{pmatrix}2&-4\\2&1\end{pmatrix},\qquad A\begin{pmatrix}x\\y\end{pmatrix}=\begin{pmatrix}2x-4y\\2x+y\end{pmatrix}$$

1. Chọn một trong ba cách đo một cặp số, cách nào cũng bỏ dấu trừ: **tổng** của hai số, **độ dài** của mũi tên tính theo Pythagoras, hoặc **số lớn nhất** trong hai số.
2. Mỗi người viết ra một cú đẩy cỡ $1$ và giấu đi. Được dùng số có dấu trừ.
3. Tính cả hai câu trả lời, rồi đo chúng theo đúng cách đã đo cú đẩy. Câu trả lời nào to hơn thì thắng. Sau đó đổi cách đo và chơi lại.

Riêng với độ dài, tìm cú đẩy có cỡ đúng bằng $1$ không dễ. Cứ dùng mấy cú này: $(1;\ 0)$, $(0;\ 1)$, $(0{,}6;\ 0{,}8)$, $(0{,}8;\ 0{,}6)$, và cũng những số ấy thêm một hoặc hai dấu trừ. Tối đầu tiên diễn ra như sau:

| Đo bằng | Người chơi | Cú đẩy | Câu trả lời | Cỡ câu trả lời |
|---|---|---|---|---:|
| Tổng | Oliver | $(1;\ 0)$ | $(2;\ 2)$ | 4 |
| Tổng | Alice | $(0{,}5;\ -0{,}5)$ | $(3;\ 0{,}5)$ | 3,5 |
| Độ dài | Oliver | $(0{,}6;\ 0{,}8)$ | $(-2;\ 2)$ | 2,83 |
| Độ dài | Alice | $(0{,}8;\ 0{,}6)$ | $(-0{,}8;\ 2{,}2)$ | 2,34 |
| Số lớn nhất | Oliver | $(1;\ 1)$ | $(-2;\ 3)$ | 3 |
| Số lớn nhất | Alice | $(0;\ 1)$ | $(-4;\ 1)$ | 4 |

Bà Dunmirra nhắm mắt nghe cả sáu cú rồi nói rằng chưa ai tìm ra cú vang nhất, đo bằng cách nào cũng chưa. Hãy đoán trước: số lớn nhất trên tấm biển, bỏ dấu trừ, là $4$. Với cách đo nào thì câu trả lời có thể lớn hơn $4$? *Sau đó hãy tìm câu trả lời to nhất theo từng cách đo.*

::: {.play #worst-push}
![Hình 2. Tấm biển trên phong bì, đo bằng độ dài. Bên trái là cú đẩy (0,6; 0,8) trên đường tròn gồm mọi cú đẩy cỡ 1, bên phải là câu trả lời (-2; 2).](figs/02-vi.svg)

Làm trên giấy: theo tổng, các cú đẩy cỡ $1$ tạo thành một hình thoi, và chỉ cần thử bốn góc. Theo số lớn nhất, chúng tạo thành một hình vuông, và cũng chỉ cần thử bốn góc. Theo độ dài thì không có góc nào. Hãy tính bình phương độ dài của câu trả lời, $(2x-4y)^2+(2x+y)^2$, và nhìn những phần có $xy$. Ngoặc thứ nhất cho $-16xy$, ngoặc thứ hai cho $+4xy$. Vậy hãy cộng thêm ba lần ngoặc thứ hai, tức là $3(2x+y)^2$, thì mọi phần có $xy$ triệt tiêu hết. Phần còn lại cho biết câu trả lời lớn nhất có thể là bao nhiêu. Muốn lớn đúng bằng ấy thì phần cộng thêm phải bằng $0$.
:::

Vì sao chỉ cần thử các góc? Một cú đẩy nằm trên cạnh của hình thoi hay hình vuông được pha từ hai góc ở hai đầu cạnh ấy, và hai phần pha cộng lại bằng $1$. Câu trả lời cũng pha từ hai câu trả lời theo đúng hai phần ấy, mà thứ pha ra thì không bao giờ lớn hơn cái lớn hơn trong hai cái đem pha.

### Thí nghiệm thứ hai: hai sợi mì bắt chéo

Bạn cần hai sợi mì Ý chưa luộc, giấy kẻ ô và cây thước. (Mì luộc rồi cũng đã được thử. Nó không phải là đường thẳng, hiểu theo nghĩa nào cũng không.)

1. Đặt hai sợi mì bắt chéo nhau. Đánh dấu chỗ chúng cắt nhau lên giấy.
2. Từ chỗ cắt, đi $100$ milimét dọc theo sợi thứ nhất, rồi đo khoảng cách ngắn nhất từ đó đến sợi thứ hai. Ta gọi khoảng cách này là độ mở. Nếu hai sợi vuông góc, độ mở là $100$ milimét. Nếu chúng nằm gần như chồng lên nhau, độ mở rất nhỏ.
3. Bây giờ đẩy sợi thứ hai sang ngang $2$ milimét, chừng bằng bề dày của chính nó, và đừng xoay. Chỗ cắt chạy đi bao xa dọc theo sợi thứ nhất?

Oliver nói $2$ milimét, vì mình chỉ đẩy có bấy nhiêu. Khi hai sợi vuông góc thì cậu đúng.

| Độ mở | Chỗ cắt chạy đi | Số điều kiện $\kappa$ |
|---:|---:|---:|
| 100 mm | 2 mm | 1 |
| 50 mm | 4 mm | 3,7 |
| 10 mm | 20 mm | 19,9 |
| 5 mm | 40 mm | 40,0 |
| 2 mm | ? | ? |

![Hình 3. Lần nào sợi thứ hai cũng bị đẩy sang ngang 2 mm. Với độ mở 50 mm, chỗ cắt chạy đi 4 mm, với độ mở 10 mm thì chạy đi 20 mm.](figs/03-vi.svg)

Lý do viết vừa một góc giấy. Đứng ở chỗ cắt cũ và đi dọc theo sợi thứ nhất. Cứ đi $100$ milimét, bạn lại rời xa vị trí cũ của sợi thứ hai một đoạn đúng bằng độ mở, chẳng hạn $10$ milimét. Sợi thứ hai sau khi bị đẩy nằm cách vị trí cũ $2$ milimét. Vậy bạn gặp nó lúc đã rời xa được $2$ milimét. Đó là một phần năm của $10$, nên bạn mới đi được một phần năm của $100$ milimét. Nói chung, chỗ cắt chạy đi $2\cdot\frac{100}{\text{độ mở}}$ milimét.

Hai sợi mì chính là hai thanh sắt ở truyện 13.3. Một đường thẳng là một phương trình có hai hệ số đứng trước $x$ và $y$, nên hai sợi mì làm thành một tấm biển hai hàng, và chỗ cắt là nghiệm phải tìm. Cột cuối ghi số điều kiện của tấm biển ấy, tức là sai số tương đối có thể lớn lên nhiều nhất bao nhiêu lần. (Ở đây cái gì cũng đo bằng độ dài. Trước hết chia mỗi hàng của tấm biển cho độ dài của chính nó. Khi đó $\kappa=\sqrt{\frac{1+c}{1-c}}$, với $c$ là côsin của góc giữa hai sợi mì. Công thức này ta tạm tin.) Hãy nhìn mấy dòng dưới: cứ đẩy một milimét thì chỗ cắt chạy đi chừng nửa $\kappa$ milimét.

Trước khi xem lời giải, hãy điền dòng cuối. Rồi làm thử. Khó đấy, và bảng đã nói vì sao: với độ mở ấy, bàn tay bạn chính là con bướm đêm.

### Thí nghiệm thứ ba: ba lá bài đi vòng tròn

Lấy ba lá bài A, B, C và đọc thứ tự của chúng từ trên xuống dưới. Có sáu thứ tự. Viết mỗi thứ tự lên một mẩu giấy rồi xếp các mẩu giấy thành vòng, lần lượt là ABC, BAC, BCA, CBA, CAB, ACB. Đặt một hạt đậu lên mẩu ABC.

Bây giờ tung một đồng xu. Ngửa thì đổi chỗ hai lá trên. Sấp thì đổi chỗ hai lá dưới. Sau đó chuyển hạt đậu đến thứ tự mới. Năm lần tung đầu của Oliver như sau:

| Lần tung | Đồng xu | Thứ tự mới |
|---:|---|---|
| 1 | ngửa | BAC |
| 2 | sấp | BCA |
| 3 | ngửa | CBA |
| 4 | sấp | CAB |
| 5 | sấp | CBA |

Mỗi lần tung, hạt đậu sang một mẩu giấy ngay bên cạnh, không bao giờ xa hơn. Vòng giấy được xếp cho đúng như vậy: hai mẩu cạnh nhau thì mẩu này thành mẩu kia khi đổi chỗ hai lá trên, hoặc hai lá dưới. Vậy hạt đậu là một con bướm đêm giữa vòng sáu ngọn đèn, như ở truyện 13.7. Hãy đặt nó về ABC và tung mười lần. Lúc ấy nó có thể nằm ở những mẩu giấy nào, và không bao giờ nằm ở những mẩu nào?

![Hình 4. Vòng sáu thứ tự. Đường màu cam là đổi chỗ hai lá trên, đường màu xanh là đổi chỗ hai lá dưới.](figs/04-vi.svg)

Cuối buổi tối có một cuộc thi giữa ba cách xáo mấy lá bài này.

| Cách xáo | Mỗi lần làm gì |
|---|---|
| Đồng xu | Ngửa thì đổi chỗ hai lá trên, sấp thì đổi chỗ hai lá dưới |
| Đồng xu có nghỉ | Trước hết tung đồng xu thứ hai. Nếu nó ngửa thì để yên, coi như xong một lần xáo. Nếu nó sấp thì tung tiếp đồng xu thứ nhất và làm như trên |
| Kiểu Oliver | Nhấc lá trên cùng ra, gieo xúc xắc. Được 1 hoặc 2 thì đặt lại lên trên, 3 hoặc 4 thì nhét vào giữa, 5 hoặc 6 thì để xuống dưới cùng |

Xáo thật đều thì mỗi thứ tự có xác suất $\frac16$. Có thứ tự được nhiều hơn $\frac16$. Phần dư ra ấy phải chuyển đi chỗ khác thì mới đều, và đó là phần lạc chỗ như ở truyện 13.7. Lúc đầu tất cả nằm ở ABC, vậy phần lạc chỗ là $\frac56$. *Cách xáo nào đưa phần lạc chỗ xuống dưới một phần trăm sớm nhất? Có cách nào không bao giờ làm được không?* Viết điều bạn đoán ra giấy, chặn dưới ấm nước, rồi hãy đếm.

::: {.play #three-shuffles}
![Hình 5. Xác suất của sáu thứ tự sau một lần xáo bằng đồng xu. Đường kẻ ngang ở mức một phần sáu.](figs/05-vi.svg)

Làm trên giấy: đặt $64$ hạt đậu lên ABC và cho đậu đi theo đúng xác suất. Với đồng xu có nghỉ, mỗi lần xáo thì một nửa số đậu của mỗi đống ở lại, một phần tư sang mẩu giấy bên trái, một phần tư sang mẩu giấy bên phải. Mọi đống phải chuyển cùng một lúc. Làm được ba lần xáo mà chưa phải cắt đôi hạt nào. Hãy so phần lạc chỗ sau lần thứ nhất, thứ hai và thứ ba, bạn sẽ thấy sau mỗi lần nó còn lại mấy phần. Rồi làm lại với đồng xu không nghỉ, khi đó mỗi đống chia đôi sang hai bên.
:::

## Câu đố

1. Một tấm biển có hai hàng $3$, $-4$ và $5$, $2$. Cỡ của nó theo tổng là bao nhiêu, theo số lớn nhất là bao nhiêu? Với số lớn nhất, hãy tìm hai cú đẩy tệ nhất khác hướng nhau, không tính hai cú chỉ ngược chiều nhau.
2. Nếu câu trả lời lại được đưa vào làm cú đẩy, tiếng vọng của tấm biển nào tắt dần? Tấm có hai hàng $\frac12$, $100$ và $0$, $\frac13$. Tấm có cả bốn chỗ đều là $0{,}6$. Tấm có hai hàng $0$, $2$ và $\frac14$, $0$.
3. Tối nào giáo sư Abel cũng lấy một phần năm số trà trong hộp. Sáng nào ông cũng đổ thêm $60$ gam. Về lâu dài, buổi sáng trong hộp có bao nhiêu trà? Lúc đầu hộp đầy hay vơi có quan trọng không?
4. Hai sợi mì có độ mở $4$ milimét. Đẩy một sợi sang ngang $1$ milimét thì chỗ cắt chạy đi bao xa? Thêm một câu cùng loại: một tấm biển có số điều kiện $1000$, và các số chỉ có sai số tương đối không quá $\frac1{100\,000}$. Như vậy ta biết gì về kết quả?
5. Lấy tấm biển trong vụ cược bánh mì kẹp, có ba hàng $10$, $1$, $1$ rồi $1$, $5$, $1$ rồi $0$, $1$, $1$, và thay mỗi số $1$ nằm ngoài đường chéo chính bằng $t$. Cho $t$ tăng dần từ $0$. Hai đường tròn nào chạm nhau đầu tiên, và khi nào? Đến $t$ bằng bao nhiêu thì các đường tròn còn bảo đảm tấm biển có nghịch đảo?
6. Trên vành trống của Euclid, hai độ cao ở hai chỗ cách nhau một phần tư vòng luôn cộng lại thành $4$. Trong bảng ở truyện 13.5, đó là $2$ và $2$, hay $2{,}96$ và $1{,}04$. Vì sao? Với một tấm biển đối xứng hai mặt số khác thì tổng ấy bằng bao nhiêu?
7. Một tấm biển có ba hàng $0$, $1$, $0$ rồi $0$, $0$, $1$ rồi $1$, $1$, $0$. Hãy vẽ sơ đồ của nó. Nó có bất khả quy không, có nguyên thủy không? Hãy đưa vào cú đẩy $(3;\ 4;\ 5)$ và nói trị riêng lớn nhất nằm giữa hai số nào.
8. Hai lá bài và một đồng xu lệch: với xác suất $\frac9{10}$ ta đổi chỗ hai lá, với xác suất $\frac1{10}$ ta để yên. Trạng thái dừng là gì, và trị riêng thứ hai bằng bao nhiêu? Sau bao nhiêu lần tung thì phần lạc chỗ còn chưa đến một phần trăm lúc đầu? Còn nếu đồng xu cân đối thì sao?

::: {.answers}
**Lời giải.**

1. Tổng hai cột, bỏ dấu trừ, là $3+5=8$ và $4+2=6$, vậy theo tổng cỡ là $8$. Tổng hai hàng là $7$ và $7$, vậy theo số lớn nhất cỡ là $7$. Cú đẩy $(1;\ -1)$ cho $(7;\ 3)$, còn $(1;\ 1)$ cho $(-1;\ 7)$. Mỗi hàng có cú đẩy tệ nhất của riêng mình.
2. Tấm thứ nhất tắt dần. Dưới đường chéo chính là số $0$, nên hai trị riêng là $\frac12$ và $\frac13$, dù mấy nhịp đầu có thể rất to. Tấm thứ hai to dần: $(1;\ 1)$ thành $(1{,}2;\ 1{,}2)$, vậy $1{,}2$ là một trị riêng, và dù số nào trên tấm biển cũng nhỏ hơn $1$ thì cũng chẳng ích gì. Tấm thứ ba tắt dần, vì cứ hai nhịp thì mọi cú đẩy chỉ còn một nửa.
3. Khi lượng trà buổi sáng đã ổn định ở $x$ gam thì $\frac45x+60=x$, vậy $x=300$. Lúc đầu có bao nhiêu không quan trọng. Chỗ trà có sẵn từ đầu, mỗi ngày chỉ còn $\frac45$, và tắt dần như một tiếng vọng.
4. Chỗ cắt chạy đi $1\cdot\frac{100}4=25$ milimét. Sai số tương đối của kết quả nhiều nhất là $1000\cdot\frac1{100\,000}=\frac1{100}$, tức là một phần trăm. Nó có thể nhỏ hơn nhiều.
5. Các sợi dây dài $2t$, $2t$ và $t$. Đường tròn quanh $10$ và đường tròn quanh $5$ chạm nhau khi $10-2t=5+2t$, tức là $t=\frac54$. Hai đường tròn quanh $5$ và quanh $1$ thì đến $t=\frac43$ mới chạm nhau. Số $0$ nằm ngoài mọi đường tròn chừng nào $1-t>0$, vậy là cho đến $t=1$, không kể chính $t=1$. Sau đó các đường tròn không bảo đảm gì nữa, nhưng thế không có nghĩa là mất nghịch đảo. Định thức bằng $50-11t^2+t^3$, và với $t=\frac54$ nó vào khoảng $34{,}8$.
6. Quay một phần tư vòng thì $(x;\ y)$ thành $(-y;\ x)$. Hai độ cao là $2x^2+2xy+2y^2$ và $2y^2-2xy+2x^2$. Cộng lại được $4(x^2+y^2)=4$. Với hai hàng $a$, $b$ và $b$, $c$ thì hai phần ở giữa cũng triệt tiêu như thế, và tổng là $a+c$. Nếu lấy chỗ cao nhất và chỗ thấp nhất, ta thấy $a+c$ cũng là tổng hai trị riêng.
7. Theo sơ đồ, mặt số 1 góp vào mặt số 3, mặt số 2 góp vào mặt số 1 và 3, mặt số 3 góp vào mặt số 2. Từ mặt số nào cũng đến được mọi mặt số khác, vậy tấm biển bất khả quy. Có một đường vòng 2 bước, từ 2 sang 3 rồi về 2, và một đường vòng 3 bước, từ 1 sang 3 sang 2 rồi về 1. Có cả hai loại đường vòng thì không cú đẩy nào phải luân phiên mãi, và sau 5 nhịp thì mặt số nào cũng đến được mọi mặt số. Tấm biển nguyên thủy. Câu trả lời cho $(3;\ 4;\ 5)$ là $(4;\ 5;\ 7)$, với các thương $\frac43$, $\frac54$ và $\frac75$. Vậy trị riêng lớn nhất nằm giữa $1{,}25$ và $1{,}4$. (Nó vào khoảng $1{,}325$.)
8. Tấm biển có hai hàng $0{,}1$, $0{,}9$ và $0{,}9$, $0{,}1$. Ở trạng thái dừng, mỗi thứ tự có xác suất $\frac12$. Hiệu $(1;\ -1)$ thành $(-0{,}8;\ 0{,}8)$, vậy trị riêng thứ hai là $-0{,}8$: mỗi lần tung, bên có xác suất lớn hơn lại đổi sang bên kia, và tiến gần thêm đến một nửa. Phần còn lại là $0{,}8^k$, bằng $0{,}0115$ sau $20$ lần và $0{,}0092$ sau $21$ lần. Vậy phải tung $21$ lần. Đồng xu cân đối thì chỉ một lần tung là đều hẳn, vì trị riêng thứ hai bằng $0$.

*Cú đẩy vang nhất.* Cả ba cách đo đều vượt được $4$. Theo tổng, lớn nhất là $5$, với $(0;\ 1)$ và câu trả lời $(-4;\ 1)$. Theo số lớn nhất, lớn nhất là $6$, với $(1;\ -1)$ và câu trả lời $(6;\ 1)$. Theo độ dài, tính cả phần cộng thêm, ta được $20(x^2+y^2)=20$, nên câu trả lời dài nhiều nhất là $\sqrt{20}\approx4{,}47$. Muốn đạt được thì $2x+y=0$, tức là cú đẩy $(1;\ -2)$ chia cho $\sqrt5$, khoảng $(0{,}45;\ -0{,}89)$. Câu trả lời là khoảng $(4{,}47;\ 0)$. Các cú đẩy ngược chiều cũng to đúng như vậy.

*Dòng cuối của bảng sợi mì.* Chỗ cắt chạy đi $2\cdot\frac{100}2=100$ milimét, và $\kappa$ vào khoảng $100$.

*Đồng xu và vòng giấy.* Đánh số các mẩu giấy từ $0$ đến $5$, bắt đầu từ ABC. Mỗi lần tung đều đi từ số chẵn sang số lẻ hoặc ngược lại. Vậy sau mười lần tung, hạt đậu nằm ở ABC, BCA hoặc CAB, không bao giờ ở ba mẩu kia. Vì thế chỉ dùng đồng xu thì không bao giờ đều: lúc nào cũng có ít nhất một nửa xác suất lạc chỗ.

*Ba cách xáo.* Khi có nghỉ, $64$ hạt đậu thành $32$, $16$, $0$, $0$, $0$, $16$, rồi $24$, $16$, $4$, $0$, $4$, $16$, rồi $20$, $15$, $6$, $2$, $6$, $15$. Phần lạc chỗ là $\frac12$, $\frac38$, $\frac9{32}$, vậy mỗi lần còn $\frac34$. Truyện 13.7 cho cùng con số ấy với vòng sáu ngọn đèn: $\frac12+\frac12\cos\frac{2\pi}6=\frac34$. Sau $15$ lần xáo thì phần lạc chỗ xuống dưới một phần trăm. Kiểu Oliver mỗi lần còn $\frac13$ và chỉ cần $5$ lần. Lần này cậu về đầu, mà về đầu có lý do hẳn hoi.
:::

## Sổ tay của cả chương

Trong lúc mọi người dọn bàn, Alice chép bảy truyện vào một trang giấy.

| Truyện | Câu hỏi | Tính cái gì | Biết được gì | Coi chừng |
|---|---|---|---|---|
| Ba tờ thông báo | Một nhịp to được đến đâu? | Chuẩn $\lVert A\rVert$ | Không cú đẩy cỡ $1$ nào có câu trả lời lớn hơn | Nói rõ dùng thước nào |
| Tiếng vọng | Nó có tắt không? | Bán kính phổ $\rho(A)$ | Tắt đúng khi $\rho(A)<1$ | Lúc đầu có thể to lên |
| Con bướm đêm | Đọc sai thì kết quả sai đến đâu? | $\kappa(A)=\lVert A\rVert\,\lVert A^{-1}\rVert$ | Sai số tương đối lớn lên nhiều nhất mấy lần | Định thức không báo trước |
| Vòng phấn | Các trị riêng ở đâu? | Đường chéo chính, và phần còn lại của mỗi hàng | Trị riêng nào cũng nằm trong một đĩa | Có đĩa bỏ trống |
| Cái trống | Vành cao đến đâu? | Độ cao $\mathbf x^{\mathsf T}A\mathbf x$ | Chỗ cao nhất và thấp nhất là trị riêng | Chỉ khi tấm biển đối xứng |
| Giá cắm ô | Bắt đầu từ đâu thì về đâu? | Câu trả lời chia cho cú đẩy | Cuối cùng chỉ còn một hướng toàn số dương | Có số $0$ thì phải vẽ sơ đồ |
| Cỗ bài | Phải đợi bao lâu? | $\gamma$, cỡ của trị riêng thứ hai | Về lâu dài, mỗi bước còn lại bao nhiêu phần | Nếu $\gamma=1$ thì có thể không bao giờ yên |

Dưới bảng cô viết thêm một câu. Chuẩn nói về một nhịp, trị riêng nói về lâu dài, và chỉ với một số tấm biển, chẳng hạn tấm biển đối xứng đo bằng độ dài, thì hai bên mới nói cùng một điều.

::: {.verse}
**Bốn câu hỏi trên bàn bếp**

| Câu đầu: bướm đậu lệch kim,
|     Hai thanh càng giống, đi tìm càng sai.
| Câu hai: đợi ngắn hay dài?
|     Trị riêng, chính số thứ hai, nói ra.
|
| Câu ba: trống đã mất da,
|     Chỗ nào cao nhất? Hỏi qua con mèo.
| Câu tư: máy thét, máy reo,
|     Cú nào vang nhất? Tùy theo thước mình.
:::

Rồi giáo sư đem mì đi luộc, trừ hai đường thẳng. Hai đường thẳng ấy ông cất vào ngăn kéo, dán nhãn *Đã dùng*.

## Cánh cửa tiếp theo

Trong túi áo khoác, bà Dunmirra có mang lên một thứ. Đó là một chiếc máy tính nhỏ lấy từ phòng khác của xưởng, có tay quay và một ô cửa sổ hiện số. Ô cửa sổ chỉ đủ chỗ cho ba chữ số, nên số nào máy cũng làm tròn cho vừa. Dưới xưởng, hóa đơn nào người ta cũng tính bằng nó.

Oliver muốn đưa vào hai thanh sắt của truyện 13.3, nhưng cho chúng sát nhau hơn nữa, với số $1{,}001$ ở góc thay cho $1{,}01$. Cậu đặt từng chữ số một, quay tay quay, và ô cửa sổ hiện $1{,}00$.

![Hình 6. Trên giấy, hai thanh khác nhau. Trong chiếc máy chỉ giữ ba chữ số, chúng là một.](figs/06-vi.svg)

Cậu làm lại, và máy vẫn nói thế. Với chiếc máy, hai thanh giờ giống hệt nhau, mà khi hai mặt số luôn chỉ cùng một số thì chẳng ai biết được mỗi tay quay đã quay mấy vòng. Trên giấy thì tìm được. Alice nhìn trang giấy chép bảy truyện. Số nào trên đó cũng đúng tuyệt đối, hoặc ít nhất là đúng đến mức nào tùy ý. Nếu cỗ máy chỉ giữ ba chữ số, những con số ấy còn đáng giá bao nhiêu?
