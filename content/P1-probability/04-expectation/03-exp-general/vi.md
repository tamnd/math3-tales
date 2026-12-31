---
title: Một định nghĩa cho cả hai
form: 2
quote: "Đèn của tôi có đủ dầu cho mười giờ. Còn nó dùng mười giờ ấy ra sao là chuyện riêng giữa nó với bóng tối."
by: "Bác thợ làm đèn"
---

Bác thợ làm đèn bày một trăm chiếc đèn ra sàn văn phòng, xếp ngay ngắn, thành thử ông Edmund phải kiễng chân mà len về bàn của chính mình. Bác muốn cho thuê đèn từng buổi tối. Khách trả tiền từ chiều, và mỗi giờ sáng đèn 1 xu là một giá phải chăng. Khổ nỗi lúc trả tiền thì chưa ai biết chiếc đèn này sẽ cháy được bao lâu. Vì thế bác cần một con số trung bình.

Những gì có thể xảy ra đều nằm trong sổ của bác. Cứ một trăm đèn thì 20 chiếc không cháy, thời gian của chúng đúng bằng 0 giờ. 30 chiếc khác cháy đến cạn dầu, đúng 10 giờ. Còn lại 50 chiếc tắt vào khoảng giữa, và không lúc nào được ưu tiên hơn lúc nào: trong mười giờ ấy, giờ nào cũng có bấy nhiêu chiếc tắt, nửa giờ thì được một nửa số đó. Ta coi chiếc đèn tối nay là một trong một trăm chiếc này, nhắm mắt mà lấy.

![Hình 1. Một trăm chiếc đèn xếp theo thời gian cháy. Mỗi vạch mảnh là một chiếc đèn, dài bằng thời gian nó sáng.](figs/01-vi.svg)

"Một là 0, hai là ở giữa, ba là 10," Oliver nói. "Trung bình là 5 chứ còn gì nữa."

Nhưng nói vậy là coi ba trường hợp nặng như nhau, mà chúng có nặng như nhau đâu. Số đèn cháy đến cùng nhiều hơn số đèn không cháy, nên kéo trung bình về phía mình.

## Con số không thuộc về đâu cả

Ông Edmund đặt hai tấm thẻ cạnh nhau. Tấm thứ nhất dặn: ở mỗi giá trị, treo một quả cân lên một cái móc. Với những đèn không cháy thì làm được, 20 ở vạch 0. Với những đèn cháy đến cùng cũng được, 30 ở vạch 10. Nhưng 50 đèn ở giữa thì chẳng có móc nào, vì không thời điểm riêng lẻ nào có trọng lượng.

Tấm thứ hai dặn: lấy một tấm ván mà cưa thành lát. Với 50 đèn ở giữa thì làm được, vì chúng là một tấm ván phẳng từ 0 đến 10. Nhưng những đèn không cháy thì không nhét vào ván được. Một phần năm số đèn dồn hết vào một điểm. Lát gỗ ở vạch 0 có hẹp đến đâu cũng phải chứa ít nhất 20 đèn. Cứ cho tấm ván ở đó dày tùy ý, chẳng hạn dày đến mức một giờ chứa được 100 đèn. Khi ấy lát rộng một phần trăm giờ chứa 1 đèn, lát hẹp bằng nửa thế chứa nửa đèn. Không độ dày hữu hạn nào đủ cả.

![Hình 2. Hai quả cân trên móc và một tấm ván phẳng ở giữa. Mỗi tấm thẻ chỉ có chỗ cho một phần số đèn.](figs/02-vi.svg)

Alice làm điều mà phần lớn chúng ta sẽ làm. Cô coi cả tấm ván như một quả cân 50, treo ở chính giữa nó, vạch 5, rồi cộng lại:

$$\frac{20\cdot0+50\cdot5+30\cdot10}{100}=5{,}5$$

Trông hợp lý, và quả thật là đúng. Nhưng ông Edmund không đặt bút ký chỉ vì một thứ trông hợp lý. Tấm thẻ thứ nhất nói về móc, tấm thứ hai nói về ván, chẳng tấm nào cho phép ghép hai thứ vào nhau. "Rồi mai kia," ông nói, "sẽ có người mang đến một thứ mà ta chẳng có thẻ nào để dùng."

Ông cần một lời dặn chung cho mọi biến ngẫu nhiên. Lời dặn ấy nằm trong túi áo gi lê của ông.

## Chiếc đồng hồ chỉ tính giờ đã trọn

Đồng hồ của ông Edmund có một kim, và cái kim ấy nhảy từng giờ một. Bốn giờ kém bảy phút, nó chỉ số 3, vì giờ nào chưa trọn thì coi như chưa có. Theo chiếc đồng hồ này, cả đời ông chưa từng đến muộn. Dù lúc ấy là mấy giờ, số nó ghi không bao giờ vượt giờ thật.

Bây giờ ông dùng nó để bấm giờ cho đèn. Đèn nào tắt sau 3 giờ 40 phút thì được ghi 3. Đèn có làm gì đi nữa, đồng hồ cũng chỉ nói được một trong các số 0, 1, 2, cho đến 10. Đó là mười một giá trị, mà mười một giá trị thì cần mười một cái móc!

| Đồng hồ ghi | 0 | mỗi số từ 1 đến 9 | 10 |
|---|---|---|---|
| Số đèn trên 100 | $20+5=25$ | 5 | 30 |

Ở số 0 có 20 đèn không cháy và 5 đèn tắt ngay trong giờ đầu. Mỗi giờ sau lại có 5 đèn tắt. Còn 30 đèn cháy đến cùng thì đã trọn giờ thứ mười. Vậy trung bình của các số đồng hồ ghi là một tổng như trong truyện 4.1:

$$\frac{25\cdot0+5\,(1+2+\cdots+9)+30\cdot10}{100}=\frac{225+300}{100}=5{,}25$$

Con số này quá thấp, vì đèn nào cũng bị bớt xuống giờ tròn. Nhưng không đèn nào mất đến một giờ, nên trung bình đúng chỉ cao hơn nó nhiều nhất là 1. Đồng hồ nhảy từng nửa giờ thì tốt hơn. Giờ tròn nào nó cũng ghi được, một số đèn được ghi thêm nửa giờ, và không đèn nào bị ghi ít đi. Sau đó đến đồng hồ một phần tư giờ, rồi một phần tám giờ.

![Hình 3. Mười lăm chiếc đèn tắt trong khoảng từ 3 đến 6 giờ, theo cách ghi của hai chiếc đồng hồ. Màu cam là phần thời gian bị bỏ đi. Với nửa giờ, phần ấy chỉ còn chừng một nửa.](figs/03-vi.svg)

| Đồng hồ nhảy từng | Trung bình nó ghi | Còn thiếu so với 5,5 |
|---|---:|---:|
| 1 giờ | 5,25 | 0,25 |
| $\frac12$ giờ | 5,375 | 0,125 |
| $\frac14$ giờ | 5,4375 | 0,0625 |
| $\frac18$ giờ | 5,46875 | 0,03125 |

Cột cuối có lý do của nó. Đèn không cháy và đèn cháy đến cùng chẳng mất gì. Chỉ có 50 đèn kia bị thiệt. Chúng tắt ở bất kỳ chỗ nào giữa hai vạch, nên trung bình mỗi đèn mất nửa bước nhảy. Số đèn ấy là một nửa tổng số, vậy trung bình chung hụt một phần tư bước nhảy. Bước nhảy ngắn lại bao nhiêu tùy ý. Vì thế các trung bình leo dần lên $5{,}5$, đến gần bao nhiêu cũng được mà không bao giờ vượt qua.

Từ đầu đến giờ, ta không cần hỏi chiếc đèn thuộc về móc hay thuộc về ván. **Chiếc đồng hồ gộp mọi đèn, thuộc cả hai loại, vào một bảng hữu hạn.**

::: {.verse}
**Chiếc đồng hồ một kim**

| Đồng hồ có một chiếc kim,
| Giờ chưa trọn vẹn thì im không dời.
| Bốn giờ, thiếu bảy phút thôi,
| Hỏi kim, kim cứ trả lời: "Mới ba."
|
| Chiếc sau vạch khắc dày ra,
| Số ghi chẳng bớt, chỉ là nhích lên.
| Gần giờ thật, đến sát bên,
| Mà không một chiếc vượt trên bao giờ.
:::

## Thêm vạch, và một vạch cuối cùng

Còn thiếu một điều. Đèn thì sau 10 giờ là hết, nhưng một lá thư có thể đi bao lâu cũng được, mà đồng hồ có vô số vạch thì lại cần vô số móc. Vậy mỗi đồng hồ phải có một vạch cuối cùng. Lâu hơn thế nữa, nó cứ ghi vạch cuối và bỏ cuộc.

Đồng hồ thứ nhất nhảy từng $\frac12$ giờ và bỏ cuộc ở 1. Đồng hồ thứ hai nhảy từng $\frac14$ giờ và bỏ cuộc ở 2. Đồng hồ thứ ba nhảy từng $\frac18$ giờ và bỏ cuộc ở 3. Cứ thế, chiếc sau có bước nhảy ngắn bằng nửa chiếc trước và cầm cự lâu hơn một giờ. Ta hãy theo dõi một chiếc đèn cháy đúng $1{,}7$ giờ.

| Đồng hồ | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|
| Bước nhảy | $\frac12$ | $\frac14$ | $\frac18$ | $\frac1{16}$ |
| Bỏ cuộc ở | 1 | 2 | 3 | 4 |
| Với 1,7 giờ thì ghi | 1 | 1,5 | 1,625 | 1,6875 |

![Hình 4. Một chiếc đèn cháy 1,7 giờ và bốn đồng hồ đầu tiên. Mỗi đồng hồ ghi vạch cuối cùng mà đèn đã đi qua.](figs/04-vi.svg)

Lúc đầu đồng hồ bỏ cuộc quá sớm. Sau đó chỉ còn thiếu chưa đến một bước nhảy, mà bước nhảy thì co dần về 0. Thời gian hữu hạn nào cũng vậy. Do đó, với mọi biến ngẫu nhiên $X\ge0$, đồng hồ nào cũng có một bảng hữu hạn và một trung bình như trong truyện 4.1. Các trung bình ấy không bao giờ giảm. Khi đó chỉ có hai trường hợp (N1, tập về giải tích, chứng minh điều này): hoặc chúng leo dần tới một số, gọi là **giới hạn** của chúng, hoặc chúng lớn hơn mọi số. Ông Edmund chép vào một tấm thẻ mới: **trung bình của $X$ là giới hạn của các trung bình mà đồng hồ cho.** Trong trường hợp sau, ta nói nó bằng vô cực.

Đây có phải là loại trung bình thứ ba, bên cạnh hai loại đã có? Không. Với con số treo trên móc, nó cho đúng tổng của truyện 4.1. Với tấm ván, nó cho đúng tích phân của truyện 4.2, trong đó Alice cũng làm tròn xuống rồi lấy lát mỏng dần. Ta tạm tin cả hai điều này. Chứng minh nằm trong N6, tập về độ đo.

Bác thợ làm đèn có ý kiến. Đồng hồ của bác mua lại từ một con tàu, nó chia mỗi giờ làm ba, rồi mỗi phần lại chia ba nữa. Vậy bác có ra một trung bình khác không? Đồng hồ của bác cho $5{,}25$, rồi $5{,}417$; $5{,}472$ và $5{,}491$. Lần nào cũng thiếu một phần tư bước nhảy, nên nó cũng leo tới $5{,}5$. Những họ đồng hồ khác cũng cho đúng trung bình ấy, miễn là đủ ba điều: không chiếc nào ghi vượt giờ thật, chiếc sau không ghi ít hơn chiếc trước, và thời gian nào cũng được ghi sát đến mức tùy ý. Chứng minh này cũng nằm trong N6.

![Hình 5. Hai họ đồng hồ, một họ chia đôi, một họ chia ba. Cả hai cùng leo tới 5,5 và không họ nào vượt qua.](figs/05-vi.svg)

## Khi con số có thể xuống dưới 0

Quy tắc trên dành cho những con số không âm. Nhưng Oliver đã kịp đánh cược. Mỗi giờ cháy quá năm giờ, cậu được bác thợ làm đèn trả 1 xu, mỗi giờ thiếu so với năm giờ, cậu phải trả 1 xu. Đến đây thì câu "không bao giờ vượt giờ thật" thành ra lúng túng: lỗ $1{,}7$ xu thì phải ghi lỗ 1 hay lỗ 2?

Vì thế ông Edmund không bao giờ để lãi và lỗ chung một trang. Ông có hai cuốn sổ. Một cuốn ghi tiền lãi, không lãi thì ghi 0. Cuốn kia ghi tiền lỗ, không lỗ thì ghi 0. Cả hai cuốn chỉ chứa những số không âm, và cuốn nào cũng có trung bình của nó.

* **Sổ lãi.** 30 đèn cháy đến cùng, mỗi đèn mang về 5 xu. Trong 50 đèn ở giữa, có 25 đèn tắt sau giờ thứ năm, trung bình mang về $2{,}5$ xu. Cộng lại là $150+62{,}5=212{,}5$ xu cho một trăm đèn, tức là $2{,}125$ xu mỗi đèn.
* **Sổ lỗ.** 20 đèn không cháy, mỗi đèn mất 5 xu, và 25 đèn còn lại trung bình mất $2{,}5$ xu. Cộng lại là $100+62{,}5=162{,}5$ xu, tức là $1{,}625$ xu mỗi đèn.

Trung bình của ván cược là lãi trừ lỗ, $2{,}125-1{,}625=0{,}5$. Số này khớp với đống đèn, vì $5{,}5$ giờ nhiều hơn năm giờ đúng nửa giờ.

![Hình 6. Hai cuốn sổ cho một ván cược. Mỗi đèn chỉ nằm trong một cuốn, với số giờ nó cháy hơn hoặc kém năm giờ.](figs/06-vi.svg)

Bức tường trong truyện 4.2 giờ cũng có chỗ trên tấm thẻ. Ở đó, riêng nửa phải đã có sức kéo lớn hơn mọi con số, nửa trái cũng vậy. Cả hai cuốn sổ đều có trung bình là vô cực, mà vô cực trừ vô cực thì không phải là một số. Muốn nó thành 0 hay thành 7 cũng được, chỉ cần khéo chọn thứ tự đếm. Cho nên tấm thẻ có một điều kiện: **cả hai cuốn sổ phải có trung bình hữu hạn.** Nếu không, ông Edmund không trừ, và không có trung bình nào cả.

## Con đường đã đi

![Hình 7. Đường đi từ con số thuộc cả hai loại đến một tấm thẻ duy nhất.](figs/07-vi.svg)

Tấm thẻ mới được lồng vào khung, hai tấm cũ thì nằm lại trong ngăn kéo. Khi con số chỉ thuộc một loại, chúng vẫn là cách tính nhanh.

Bác thợ làm đèn trả công bằng ánh sáng. Tối hôm ấy, một trăm chiếc đèn của bác, hay những chiếc nào chịu cháy, đứng trong khu vườn, nơi có một bữa tiệc năm mươi khách. Ở cửa, một cậu bé nhận năm mươi chiếc mũ. Cậu chất tất cả thành một đống lớn, chẳng phát vé cho ai. Lúc ra về, bao nhiêu người sẽ đội đúng mũ của mình? Đồng hồ không giúp được gì, vì con số này vốn đã là số nguyên. Cái còn thiếu là bảng xác suất. Số cách trả lại năm mươi chiếc mũ nhiều đến mức không ai chép ra nổi. Không có bảng ấy thì có tìm được trung bình không?

## Bí mật toán học

> **Khi biến ngẫu nhiên $X\ge0$.** Đồng hồ thứ $n$ làm tròn $X$ xuống bội số của $\frac1{2^n}$, và nếu được số lớn hơn $n$ thì ghi $n$. Gọi kết quả là $X_n$. Nó chỉ có hữu hạn giá trị, và
>
> $$\mathbb{E}[X]=\lim_{n\to\infty}\mathbb{E}[X_n]$$
>
> là một số hoặc là $\infty$. Đó là kỳ vọng (trung bình) của $X$.
>
> **Khi $X$ bất kỳ.** Sổ lãi là $X^+=\max(X,0)$, sổ lỗ là $X^-=\max(-X,0)$. Nếu cả hai có trung bình hữu hạn thì $X$ gọi là **khả tích**, và
>
> $$\mathbb{E}[X]=\mathbb{E}[X^+]-\mathbb{E}[X^-]$$
>
> **Khớp với những trung bình cũ:** nếu có móc thì đó là tổng của giá trị nhân xác suất, nếu có hàm mật độ $f$ thì đó là $\int_{-\infty}^{\infty}x\,f(x)\,dx$.

Ký hiệu $\lim$ đọc là "giới hạn": con số mà các số hạng đến gần bao nhiêu tùy ý, rồi từ đó không rời xa nữa. Còn $\max(a,b)$ là số lớn hơn trong hai số $a$ và $b$. Với khoản lỗ $1{,}7$ ta có $X=-1{,}7$, nên $X^+=\max(-1{,}7;\,0)=0$ và $X^-=\max(1{,}7;\,0)=1{,}7$. Các đồng hồ chỉ dùng đến những xác suất như "từ 3 đến 4 giờ". Vì thế trung bình chỉ phụ thuộc vào các xác suất ấy, tức là vào phân phối. Trong sách khác, cũng con số này được viết là $\int_\Omega X\,d\mathbb{P}$: tích phân lấy trên mọi kết quả, mỗi kết quả tính theo trọng lượng của nó. Chữ $\Omega$ là tập hợp mọi kết quả, trong truyện này là một trăm chiếc đèn.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Con số thuộc cả hai loại | Hai quả cân và một tấm ván trên một thanh | Những thời gian chờ có thể đúng bằng 0 |
| Làm tròn xuống, rồi rút ngắn bước nhảy | Chiếc đồng hồ chỉ tính giờ đã trọn | Cho mọi biến ngẫu nhiên không âm một trung bình |
| Đồng hồ kiểu gì cũng được | Chia đôi hay chia ba đều leo tới 5,5 | Chọn cách chia nào dễ tính |
| Tách lãi và lỗ | Hai cuốn sổ, cả hai hữu hạn | Biết khi nào được phép trừ |

## Thử nghĩ xem

1. Ở một bến xe, một nửa số lần đã có sẵn xe, bạn chờ 0 phút. Những lần khác, bạn chờ một thời gian bất kỳ từ 0 đến 10 phút, lúc nào cũng như lúc nào. Thời gian chờ trung bình là bao nhiêu? Đồng hồ chỉ ghi phút tròn thì cho bao nhiêu?
2. Vì sao vừa phải chia vạch nhỏ dần, vừa phải dời vạch cuối cùng ra xa? Nếu vạch cuối cứ ở mãi số 1 thì hỏng ở đâu?
3. Trong một trò chơi, sổ lãi có trung bình 3, còn sổ lỗ có trung bình là vô cực. Trò chơi ấy có khả tích không?

::: {.answers}
**Lời giải.** 1. $\frac12\cdot0+\frac12\cdot5=2{,}5$ phút. Ở trường hợp sau, đồng hồ làm mất trung bình nửa phút, ở trường hợp đầu không mất gì, nên nó nói $2{,}25$. 2. Khi ấy mọi thời gian quá 1 đều bị ghi là 1, dù vạch có nhỏ đến đâu. Các trung bình leo tới trung bình của "$X$, nhưng nhiều nhất là 1", và số này quá nhỏ nếu $X$ vượt quá 1 với xác suất dương. 3. Không. Cả hai cuốn sổ phải có trung bình hữu hạn. Không ai đưa ra được một giá công bằng hữu hạn cho trò chơi này.
:::

## Ghi chú lịch sử

**Một tích phân cho mọi thứ có trọng lượng.** Henri Lebesgue trình bày tích phân mới của mình trong một bài ngắn đăng ở *Comptes Rendus*, tập báo cáo của Viện Hàn lâm Khoa học Paris, ngày 29 tháng 4 năm 1901. Hồi ấy ông đang dạy ở một trường trung học, Lycée Centrale tại Nancy. Lý thuyết đầy đủ trở thành luận án tiến sĩ của ông, *Intégrale, longueur, aire* ("Tích phân, độ dài, diện tích"), trình ở Paris năm 1902, in ngay trong năm đó và dày 130 trang. Năm 1933, trong cuốn *Grundbegriffe der Wahrscheinlichkeitsrechnung* ("Những khái niệm cơ bản của lý thuyết xác suất"), Andrey Kolmogorov dựng toàn bộ lý thuyết xác suất từ một vài tiên đề. MacTutor so cách làm của ông với cách Euclid trình bày hình học.

*Nguồn: MacTutor, Đại học St Andrews: "Henri Léon Lebesgue" và "Andrey Nikolaevich Kolmogorov".*
