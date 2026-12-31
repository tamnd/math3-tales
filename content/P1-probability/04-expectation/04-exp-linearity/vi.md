---
title: Năm mươi chiếc mũ
form: 2
quote: "Ai cũng có mũ đội về. Tôi không hiểu người ta còn phàn nàn cái gì."
by: "Cậu bé trông phòng gửi mũ"
---

Cậu bé trông phòng gửi mũ ở bữa tiệc trong vườn có tấm lòng tốt, và khổ là ở chỗ ấy. Hễ có người khách nào ra, cúi chào và nói "Cho tôi xin chiếc mũ", là cậu nhặt ngay một chiếc trên đống mũ, tươi cười đưa cho. Mũ của ai thì cậu không hỏi. Cậu nghĩ, người có mũ vui hơn người không có mũ, mà có bao nhiêu khách thì có bấy nhiêu mũ, vậy cuối cùng ai cũng sẽ vui.

Bà chủ tiệc đã đoán trước chuyện này. Để giữ không khí vui vẻ, bà hứa một phần thưởng: cứ mỗi vị khách ra về dưới đúng chiếc mũ của mình, bà thưởng 1 xu. Nhưng bà không thích phải trả một khoản mà mình chưa biết. Ông Edmund cũng có mặt trong bữa tiệc, thế là bà nhờ ông đứng ra trả thưởng, còn bà trả cho ông một giá cố định, ngay bây giờ, trước khi người khách đầu tiên ra về.

Muốn có giá thì trước hết phải có mô hình. Có 50 khách, 50 chiếc mũ, mỗi khách nhận một chiếc. Cậu bé xáo đống mũ lên và không nhìn, nên ta giả định: **mọi thứ tự trả mũ đều nặng như nhau.** Số khách đội đúng mũ có thể là 0, là 50, hoặc gần như bất cứ số nào ở giữa. Trung bình của nó là bao nhiêu?

Oliver bảo 5, vì cậu thấy mười người trúng một là phải. Cậu còn nói thêm: nếu có 500 khách thì được 50.

![Hình 1. Cậu bé, đống mũ, và mấy vị khách vừa được cậu chiều lòng.](figs/01-vi.svg)

## Ông Edmund xin thêm giấy

Ông Edmund làm việc ông vẫn làm. Ông kẻ bảng cho mọi trường hợp. Người khách đầu có thể nhận bất kỳ chiếc nào trong 50 chiếc, người thứ hai bất kỳ chiếc nào trong 49 chiếc còn lại, người thứ ba trong 48 chiếc, và cứ thế. Vậy bảng có $50\cdot49\cdot48\cdots2\cdot1$ hàng. Con số ấy dài 65 chữ số. Ông viết thư về văn phòng xin thêm giấy, và vì chẳng tin gì bưu điện, ông viết hai lá.

Trong lúc ông chờ, Alice thu bữa tiệc nhỏ lại. Ba khách thôi, chẳng hạn cô, Oliver và Giáo sư Abel. Với ba chiếc mũ chỉ có $3\cdot2\cdot1=6$ thứ tự, viết gọn trên một chiếc khăn giấy. Trong bảng, 1 nghĩa là "đúng mũ mình", 0 nghĩa là "mũ người khác".

| Trường hợp | Alice | Oliver | Abel | Số mũ đúng |
|---|---:|---:|---:|---:|
| 1 | 1 | 1 | 1 | 3 |
| 2 | 1 | 0 | 0 | 1 |
| 3 | 0 | 1 | 0 | 1 |
| 4 | 0 | 0 | 1 | 1 |
| 5 | 0 | 0 | 0 | 0 |
| 6 | 0 | 0 | 0 | 0 |

![Hình 2. Sáu trường hợp. Mỗi người một màu, mũ cùng màu là mũ của chính người ấy.](figs/02-vi.svg)

Sáu trường hợp nặng như nhau, nên trung bình là $\frac{3+1+1+1+0+0}6=1$. Với bốn khách thì có 24 trường hợp, ngồi chép hết vẫn được, miễn là ấm trà còn nóng:

| Số mũ đúng trong 4 khách | 0 | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|---:|
| Số trường hợp | 9 | 8 | 6 | 0 | 1 |

Trung bình là

$$\frac{1\cdot4+6\cdot2+8\cdot1+9\cdot0}{24}=\frac{24}{24}=1$$

Lại là 1! Bốn khách mà số mũ đúng cũng chẳng nhiều hơn ba khách. Không thể là tình cờ được. Nhưng cột cuối của bảng đầu ghi 3, 1, 1, 1, 0, 0, nhìn vào đó chẳng ai thấy được lý do.

## Xoay ngang chiếc khăn giấy

Alice bèn xoay chiếc khăn giấy một góc vuông, và thế là xong.

Cả bảng có 6 số 1. Vừa rồi cô đếm theo từng trường hợp, tức là đếm theo hàng. Nhưng cũng có thể đếm theo từng người, tức là theo cột. Vẫn chừng ấy số 1, nên tổng phải như cũ. Chỉ khác là bây giờ bước nào cũng dễ. Cột của Alice có hai số 1 trong sáu trường hợp. Cột của Oliver có hai. Cột của Abel có hai. Không vị khách nào được ưu tiên hơn ai, vậy các cột *phải* giống nhau.

![Hình 3. Vẫn sáu số 1 ấy, đếm theo hàng và đếm theo cột. Các hàng mỗi hàng một kiểu, các cột thì giống hệt nhau.](figs/03-vi.svg)

Mà một cột thì điền được ngay, chẳng cần bảng. Lấy một người trong 50 khách. Người ấy nhận được một trong 50 chiếc mũ, chiếc nào cũng dễ gặp như chiếc nào, và chỉ có một chiếc đúng. Vậy xác suất là $\frac1{50}$. Con số bằng 1 nếu một biến cố xảy ra, bằng 0 nếu không, gọi là **biến chỉ báo** của biến cố ấy. Trung bình của nó đúng bằng xác suất của biến cố, như ta đã thấy trong truyện 4.1. Ở đây đó là $\frac1{50}$. Bây giờ cộng cả 50 người:

$$\underbrace{\tfrac1{50}+\tfrac1{50}+\cdots+\tfrac1{50}}_{50\text{ người}}=1$$

Một xu. Với ba khách thì đó là $3\cdot\frac13$, với năm trăm khách thì đó là $500\cdot\frac1{500}$. Khách càng đông thì càng nhiều người có thể gặp may, nhưng mỗi người lại có càng nhiều chiếc mũ sai, và hai điều ấy bù cho nhau vừa khít. Ông Edmund có giá của mình từ lâu trước khi giấy đến. Giấy thì chẳng bao giờ đến, và ông vẫn giữ biên lai.

::: {.verse}
**Cậu bé tốt bụng**

| Cậu trao mũ, cậu cúi chào,
| Mũ này của bác khách nào, chẳng hay.
| Năm mươi chiếc mũ trao tay,
| Có bao chiếc mũ đúng ngay chủ rồi?
|
| Kể ra mọi cách, than ôi,
| Sáu lăm chữ số, đến đời nào ra.
| Hỏi riêng một bác thôi mà:
| Năm mươi phần nhỏ gộp là một xu.
:::

## "Nhưng họ phụ thuộc vào nhau!"

Oliver bắt được một chỗ hở. "Nếu 49 người đã đội đúng mũ," cậu nói, "thì người cuối cùng cũng phải đúng. Có còn chiếc nào khác đâu. Vậy những chiếc mũ dính dáng đến nhau, không được xét riêng từng chiếc!"

Nửa đầu thì đúng. Không thể có đúng 49 trong 50 chiếc mũ về đúng chủ. Các vị khách **phụ thuộc** vào nhau: biết chuyện của người này thì cũng biết thêm được về người kia. Nhưng nửa sau thì sai, và rất nên nhìn kỹ xem vì sao.

Hãy nhìn một trường hợp, chẳng hạn trường hợp 1. Ở đó số mũ đúng là $1+1+1$. Ở trường hợp 2, nó là $1+0+0$. Trong từng trường hợp một, tổng bao giờ cũng bằng các phần cộng lại, vì cột cuối nghĩa là như vậy. Bây giờ cho mỗi trường hợp trọng lượng của nó rồi cộng tất cả. Cộng theo hàng trước hay cộng theo cột trước thì vẫn là cộng chừng ấy tích số. Không lúc nào có ai hỏi các số 1 của Oliver nằm ở *những hàng nào*. Bạn cứ đẩy chúng lên xuống trong cột của cậu, tùy thích. Các hàng và tổng của chúng thay đổi, nhưng tổng của cột ấy vẫn thế, cho nên tổng chung cũng vẫn thế.

![Hình 4. Ở cả hai bảng, mỗi cột có hai số 1. Bên trái, các số 1 đứng chụm vào nhau, bên phải chúng tránh nhau. Tổng của các hàng khác nhau, mà trung bình đều là 1.](figs/04-vi.svg)

Vậy với hai con số $X$ và $Y$ cùng thuộc về những trường hợp ấy:

$$\mathbb{E}[X+Y]=\mathbb{E}[X]+\mathbb{E}[Y]$$

**Trung bình của một tổng bằng tổng các trung bình, dù các phần có phụ thuộc vào nhau hay không.** Chỉ cần một điều kiện: cả hai trung bình đều phải tồn tại. Cũng theo lối ấy, ta có thể nhân đôi mọi hàng, hay cộng thêm 3 xu vào mỗi hàng. Nếu bà chủ tăng gấp đôi phần thưởng và cho cậu bé thêm 3 xu thì giá là $2\cdot1+3=5$. Và nếu một hợp đồng không khi nào trả nhiều hơn một hợp đồng khác thì giá công bằng của nó cũng không cao hơn.

Ta vừa thấy lý do cho những bảng có hữu hạn trường hợp. Với những tấm ván và những con số thuộc cả hai loại, ta bấm giờ cả hai con số bằng những chiếc đồng hồ trong truyện 4.3. Với mỗi đồng hồ, các bảng đều hữu hạn nên quy tắc đúng. Cộng hai số đã làm tròn lại, ta được một họ đồng hồ cho tổng, mà theo truyện 4.3 thì họ đồng hồ nào cũng leo tới đúng trung bình. (Đó là điều ta đã tạm tin, chờ N6, tập về độ đo.)

Đây là công cụ cho mọi câu hỏi "có bao nhiêu cái, bao nhiêu người". Đừng tìm xác suất của từng con số 0, 1, 2, 3. Hãy cho mỗi vị khách, mỗi đồng xu, mỗi trang giấy một con số riêng, 1 hoặc 0, rồi cộng các xác suất. Tung đồng xu 100 lần thì trung bình có $100\cdot\frac12=50$ lần ngửa, chẳng ai phải liệt kê các cách.

## Điều các cột không biết

Đến đây ta dễ muốn làm như thế với mọi thứ. Nhưng lập luận vừa rồi là về phép cộng. Hãy hỏi xác suất để Alice *và* Oliver cùng nhận đúng mũ, trong ba khách. Nhân hai xác suất với nhau thì được $\frac13\cdot\frac13=\frac19$. Bảng lại chỉ có một trường hợp như vậy trong sáu, tức là $\frac16$, vì "cả hai" là một tích: $1\cdot1=1$, còn lại đều là 0. Tích thì có hỏi các số 1 nằm ở những hàng nào. Vậy nói chung, trung bình của một tích không bằng tích các trung bình. Chỉ được nhân khi hai con số độc lập với nhau, theo nghĩa của truyện 2.3, chẳng hạn số chấm của hai con xúc xắc không chạm vào nhau.

Trung bình cũng không cho biết một buổi tối thông thường ra sao. Với ba khách, trong 6 trường hợp có 2 trường hợp chẳng ai đúng mũ. Với 50 khách, xác suất của chuyện ấy khoảng $0{,}368$. (Máy đã tính, theo các quy tắc đếm trong D1, tập về toán rời rạc.) Vậy là hơn một phần ba những buổi tối như thế, ông Edmund không phải trả xu nào.

![Hình 5. Số mũ đúng khi có 3, 4 và 50 khách. Các cột khác nhau, còn ngón tay lúc nào cũng ở số 1.](figs/05-vi.svg)

Trong lúc đó, bà chủ nghĩ ra một trò hay hơn. Có bao nhiêu người đúng mũ thì mỗi người trong số họ được thưởng bấy nhiêu xu. Nếu 3 người đúng thì mỗi người được 3 xu, cả thảy là 9. Nói chung, $N$ chiếc mũ đúng bây giờ tốn $N^2$ xu. Có phải lập bảng mới không? Không. Các trọng lượng vẫn giữ nguyên, chỉ có móc là dời chỗ: quả cân ở vạch 1 vẫn ở 1, quả cân ở vạch 3 dời sang 9. Với ba khách, ta được

$$\frac{2\cdot0+3\cdot1+1\cdot9}6=2$$

Lúc nào cũng làm được như vậy: muốn tìm trung bình của một giá trị tính ra từ $X$, ta đổi các giá trị và để yên trọng lượng. Nếu hai cái móc rơi vào cùng một chỗ, như $-1$ và $1$ khi đem bình phương, thì cả hai quả cân cùng treo ở đó. Nhưng đừng tính giá trị mới từ trung bình cũ. Làm thế sẽ ra $1^2=1$, trong khi giá là 2.

![Hình 6. Trên là số mũ đúng của ba khách, dưới là số xu phải trả. Trọng lượng vẫn thế, nhưng một cái móc đã dời chỗ, và điểm thăng bằng dời theo.](figs/06-vi.svg)

## Con đường đã đi

![Hình 7. Đường đi từ đống mũ đến tổng của các trung bình.](figs/07-vi.svg)

Tiệc tàn, người ta tìm thấy dưới gầm bàn một cái thùng nữa, trong đó có 50 chiếc ô. Bà chủ muốn mua bảo hiểm cho chúng trên đường về, mỗi chiếc gãy thì được trả 1 xu. Với gió ở ngọn đồi này, mỗi chiếc ô gãy với xác suất $\frac1{10}$. "Vậy là 5 xu," Alice nói, "$50\cdot\frac1{10}$, gió có thổi kiểu gì cũng thế."

Cô nói đúng. Nếu gió thổi từng cơn nhỏ, mỗi chiếc ô một số phận riêng, thì trung bình là 5. Nếu chỉ có một cơn duy nhất quyết định cho tất cả, hoặc cả 50 chiếc cùng gãy, hoặc không chiếc nào, thì trung bình cũng là 5. Ông Edmund ghi số 5 vào sổ. Rồi ông nhìn lại câu cuối cùng, lâu hơn thường lệ. Giá công bằng thì như nhau. Nhưng bạn có đặt bút ký hai tờ giấy ấy với cùng một vẻ thanh thản không?

## Bí mật toán học

> **Tính tuyến tính.** Cho $X$ và $Y$ là hai biến ngẫu nhiên trên cùng những trường hợp, cả hai đều có kỳ vọng (trung bình), và cho hai số cố định $a$, $b$. Khi đó
>
> $$\mathbb{E}[aX+bY]=a\,\mathbb{E}[X]+b\,\mathbb{E}[Y]$$
>
> kể cả khi $X$ và $Y$ phụ thuộc vào nhau. Nếu $X\le Y$ trong mọi trường hợp thì $\mathbb{E}[X]\le\mathbb{E}[Y]$.
>
> **Phép đếm.** Gọi $N$ là số biến cố xảy ra trong $n$ biến cố, và $p_k$ là xác suất của biến cố thứ $k$. Khi đó $N$ là tổng của $n$ biến chỉ báo, và
>
> $$\mathbb{E}[N]=p_1+p_2+\cdots+p_n$$
>
> **Giá trị tính ra từ $X$.** Giữ trọng lượng, đổi giá trị: $\mathbb{E}[g(X)]$ là tổng của $g(x)$ nhân $\mathbb{P}(X=x)$ trên mọi giá trị $x$, và nếu có hàm mật độ $f$ thì đó là $\int_{-\infty}^{\infty}g(x)\,f(x)\,dx$. Tổng hay tích phân ấy phải hữu hạn khi thay $g(x)$ bằng $\lvert g(x)\rvert$.

Chữ $g$ là một hàm số bất kỳ, đổi một số thành một số khác, chẳng hạn "đem bình phương". Một ví dụ nữa là $g(x)=\lvert x\rvert$, đổi mọi dấu thành dấu dương. Trong ván cược của truyện 4.3, trung bình là lãi trừ lỗ, $2{,}125-1{,}625=0{,}5$. Với $\lvert X\rvert$ thì đó là lãi cộng lỗ, $2{,}125+1{,}625=3{,}75$. Vậy bao giờ cũng có $\lvert\mathbb{E}[X]\rvert\le\mathbb{E}[\lvert X\rvert]$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Trung bình thì cộng được | Chiếc khăn giấy xoay một góc vuông | Tìm trung bình mà không cần bảng của tổng |
| Phụ thuộc cũng vẫn cộng được | Những số 1 trượt lên xuống trong cột | Mũ, lá bài, và ô trong cùng một cơn gió |
| "Bao nhiêu" là tổng của những số 1 và số 0 | Một vị khách hỏi về một chiếc mũ | Mọi câu hỏi "có bao nhiêu cái, bao nhiêu người" |
| Tích thì khác | Một trong sáu, không phải một trong chín | Chỉ nhân các trung bình khi hai con số độc lập |
| Giá trị mới, trọng lượng cũ | Một cái móc dời từ 3 sang 9 | Trung bình của bình phương |

## Thử nghĩ xem

1. Gieo hai con xúc xắc. Tìm trung bình của tổng số chấm mà không liệt kê 36 trường hợp.
2. Gieo mười con xúc xắc. Trung bình có bao nhiêu mặt sáu? Nếu dán mười con dính vào nhau, lúc nào cũng ra cùng một số, thì có gì thay đổi?
3. Chỉ có hai vị khách. Hãy viết ra mọi trường hợp. Số mũ đúng trung bình là bao nhiêu, và số mũ đúng bằng với trung bình của nó được mấy lần?

::: {.answers}
**Lời giải.** 1. Một con xúc xắc có trung bình $\frac{1+2+3+4+5+6}6=3{,}5$. Vậy tổng có trung bình $3{,}5+3{,}5=7$. 2. $10\cdot\frac16=\frac53$, chưa đến 2. Nếu dán dính thì trung bình vẫn thế, nhưng bây giờ hoặc có 10 mặt sáu, hoặc không có mặt nào. 3. Hoặc cả hai cùng đúng, hoặc cả hai cùng sai, mỗi trường hợp với xác suất $\frac12$. Trung bình là $\frac12\cdot2+\frac12\cdot0=1$, còn số mũ đúng thì không bao giờ bằng 1.
:::

## Ghi chú lịch sử

**Trò chơi số mười ba.** Pierre Rémond de Montmort (1678 đến 1719) viết một cuốn sách về các trò may rủi, *Essay d'analyse sur les jeux de hazard*, in năm 1708. Trong đó có trò Treize, tiếng Pháp nghĩa là "mười ba". Người chia bài lật từng lá và đếm to "một", "hai", "ba", cho đến "mười ba". Người ấy thắng nếu một lá bài đúng với số vừa đếm. Nếu chỉ có mười ba lá khác nhau thì đây chính là phòng gửi mũ của chúng ta. Bộ bài đầy đủ có bốn lá cho mỗi số, nên khó hơn. Montmort hỏi giá trị kỳ vọng của trò chơi đối với người chia bài. Ông bàn bài toán này qua thư với Nicolaus Bernoulli, và bản in lần hai năm 1713 có cả những lá thư ấy lẫn một lời giải. Năm 1743, Leonhard Euler cũng viết về bài toán này.

*Nguồn: MacTutor, Đại học St Andrews: "Pierre Rémond de Montmort" và trang riêng về trò Treize.*
