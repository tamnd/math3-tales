---
title: Thế giới nằm ngoài một thế giới
form: 2
quote: "Hướng nào tôi cũng đã đi thử. Xin báo cáo: thế giới toàn là giấy."
by: "Con kiến trên bàn đọc sách"
---

Đối với một tờ giấy, trên đời này ngoài tờ giấy ra chẳng còn gì khác. Con kiến sống trên đó đi được sang phải, sang trái, lên đầu trang, xuống cuối trang, và đi chéo kiểu nào cũng được. Nếu tờ giấy rộng vô tận, con kiến có đi cả năm thì dưới chân vẫn là giấy.

Tờ giấy trong truyện này được ghim trên bàn đọc sách trong thư viện của giáo sư Abel. Mặt bàn dốc như mái nhà, mép dưới có một thanh gỗ chặn lại, kẻo sách tuột xuống thảm trước khi người đọc kịp ngồi vào ghế. Giáo sư đi câu, để quên cây bút chì. Oliver đã hứa sẽ dựng bút lên cho thật vuông góc với tờ giấy, và cược luôn bữa tối của mình. Còn cô bé Alice thì muốn biết bên ngoài một tờ giấy có những gì, và liệu có kể ra hết được không.

Oliver dựng cây bút thẳng đứng như cột đèn. Rồi cậu áp chiếc ê ke sắt của bác William vào, dọc theo mép dưới tờ giấy. Khít, không hở chút nào.

"Chín mươi độ," cậu nói. "Bữa tối vẫn còn nguyên."

Mèo Euclid nãy giờ ngủ trên bộ bách khoa toàn thư. Nó dậy, đi vòng sang bên kia bàn, ngắm cây bút từ phía bên hông. Rồi nó thò một chân ra khều, và cây bút lăn dọc trang giấy, vượt qua thanh gỗ, chui tọt xuống gầm tủ sách.

![Hình 1. Vẫn một cây bút, nhìn từ phía trước và nhìn từ bên hông. Lần thử thứ nhất thấy góc vuông, lần thử thứ hai thì không.](figs/01-vi.svg)

## Thử một lần chưa đủ

Đứng ở bên hông mà nhìn thì rõ. Mặt bàn thì dốc, cây bút thì thẳng đứng, nên so với tờ giấy thì bút nghiêng đi khá nhiều. Bút vuông góc với một đường trên giấy và những đường song song với đường ấy, còn với các đường khác thì không.

Alice viết lại bằng số. Mép dưới tờ giấy đi theo hướng $\mathbf a=(2;-1;0)$. Cô kẻ thêm một đường nữa trên giấy, cắt ngang đường thứ nhất, theo hướng $\mathbf b=(0;1;-1)$. Hai hướng vuông góc khi tổng các tích bằng $0$, nên với mỗi cây bút cô chỉ cần tính hai tổng. Với cây bút $(x;y;z)$, hai tổng ấy là $2x-y$ và $y-z$. Muốn cả hai bằng $0$, cô chọn $x=1$, thế thì $y$ phải là $2$ và $z$ cũng phải là $2$.

| Cây bút | Với a | Với b | Vuông góc với tờ giấy? |
|---|---:|---:|---|
| thẳng đứng, (0; 0; 1) | 0 | −1 | không |
| (1; 2; 2) | 0 | 0 | có |

Nhưng vì sao hàng cuối dám ghi "có"? Trên một tờ giấy có vô số hướng, mà cô mới thử hai. Các hướng kia không phải thử sao?

Hướng nào trên giấy cũng pha được từ $\mathbf a$ và $\mathbf b$, nói theo chương 1 thì là một **tổ hợp tuyến tính** của $\mathbf a$ và $\mathbf b$. Lấy $\mathbf a+2\mathbf b=(2;1;-2)$ chẳng hạn. Tích có tính tuyến tính, nên tích của cây bút với hướng này cũng được pha y như vậy từ hai tích đã biết: $0+2\cdot0=0$. Tính thẳng cũng ra thế: $1\cdot2+2\cdot1+2\cdot(-2)=0$. Lấy toàn số $0$ mà pha thì chỉ được $0$. Thế là hai lần thử làm thay cho vô số lần. Chỉ có điều hai đường phải cắt nhau. Nếu cả hai cùng chạy dọc mép dưới, pha kiểu gì cũng không ra khỏi mép ấy, và cây bút muốn nghiêng bao nhiêu cũng được.

![Hình 2. Cây bút (1; 2; 2) vuông góc với hai đường cắt nhau, nên vuông góc với mọi đường trên giấy.](figs/02-vi.svg)

::: {.verse}
**Cây bút trên bàn dốc**

| Bút chì đứng thẳng như cau,
| Thử theo mép giấy, gật đầu: vuông ngay.
| Mèo sang bên ngắm: nghiêng thay!
| Giơ chân khều nhẹ, bút bay xuống sàn.
| Mới vuông một phía, khoan bàn,
| Thử hai đường cắt, cả ngàn đường vuông.
:::

## Căn phòng của những góc vuông

Tất cả những mũi tên trong không gian vuông góc với mọi mũi tên trên tờ giấy có một tên chung. Nếu gọi tờ giấy là $W$ thì chúng làm thành **phần bù trực giao** của $W$, viết là $W^\perp$. Ở đây, đó là đường thẳng chứa cây bút: $(1;2;2)$, mũi tên dài gấp đôi, mũi tên ngắn bằng nửa, các mũi tên ngược chiều, và mũi tên có độ dài $0$.

Căn phòng này cũng là một thế giới, tức là một không gian con. Hai mũi tên vuông góc với tờ giấy thì tổng và mọi bội số của chúng cũng vuông góc với tờ giấy. Lý do vẫn như trên: lấy toàn số $0$ mà pha thì chỉ được $0$.

Oliver cứ tưởng "phần bù" là tất cả những gì còn lại, tức là cả không gian trừ tờ giấy. Đó là chuyện khác, và rộng hơn nhiều. Đúng lúc ấy có con ruồi đậu trên một sợi tơ nhện giữa không trung, chẳng ở trên giấy, cũng chẳng ở trên đường thẳng của cây bút. Hầu hết các điểm trong không gian đều như vậy.

![Hình 3. Tờ giấy, đường thẳng của cây bút, và con ruồi không ở trên cái nào cả.](figs/03-vi.svg)

## Con ruồi ở đâu?

Ấy thế mà hai căn phòng là đủ cho con ruồi. Tính từ chân cây bút, con ruồi ở $\mathbf x=(3;3;0)$. Alice đem hướng cây bút $\mathbf n=(1;2;2)$ ra hỏi như trong truyện trước, có thêm phép chia vì $\mathbf n$ không dài bằng $1$:

$$\frac{\langle\mathbf n,\mathbf x\rangle}{\langle\mathbf n,\mathbf n\rangle}=\frac{3+6+0}{1+4+4}=\frac99=1$$

Vậy tới chỗ con ruồi phải leo đúng một mũi tên bút chì. Bớt mũi tên ấy ra, còn lại $(3;3;0)-(1;2;2)=(2;1;-2)$. Phần còn lại này ta đã gặp rồi, chính là $\mathbf a+2\mathbf b$, pha từ hai đường trên giấy, cho nên nằm trên tờ giấy:

$$(3;3;0)=(2;1;-2)+(1;2;2)$$

May chăng? Không. Phần còn lại lúc nào cũng vuông góc với cây bút, vì cả phần bút chì đã được bớt đi rồi. Ở đây $2+2-4=0$. Mà cái gì vuông góc với cây bút thì nằm trên tờ giấy. Thật vậy, nếu $x+2y+2z=0$ thì $y=-\tfrac x2-z$, và viết được ngay cách pha:

$$(x;y;z)=\tfrac x2\,\mathbf a-z\,\mathbf b$$

Muốn tới con ruồi, hãy đi bộ một quãng trên giấy rồi leo dọc theo cây bút. Điểm nào trong không gian cũng tới được như thế: trước hết hỏi xem phải leo bao nhiêu phần bút chì, phần còn lại là của tờ giấy. Trong không gian rộng hơn, ta có thể bắt đầu ngay từ thế giới $W$: lần lượt hỏi từng hướng của $W$, miễn là các hướng ấy vuông góc với nhau từng đôi một, thì phần còn lại sau cùng vuông góc với cả $W$, tức là nằm trong $W^\perp$, đúng theo nghĩa của tên gọi ấy. Truyện 10.5 sẽ cho biết cách tìm những hướng như thế.

Hai người có thể tới con ruồi bằng hai cách khác nhau kiểu ấy không? Nếu có, hai quãng đi bộ chênh nhau một mũi tên, và hai quãng leo chênh nhau đúng mũi tên ấy quay ngược lại. Mũi tên chênh lệch đó sẽ nằm trong cả hai căn phòng. Nhưng mũi tên nằm trong cả hai phòng thì vuông góc với chính mình, tức là dài bằng $0$. Vậy chỉ có một cách. Cũng vì thế mà hai căn phòng chỉ gặp nhau ở một điểm, ngay chân cây bút.

Giờ thì đếm được rồi. Tờ giấy có $2$ chiều, đường thẳng của cây bút có $1$ chiều, và $2+1=3$ là số chiều của không gian. Đó không phải chuyện tình cờ. Lấy hai hướng $\mathbf a$, $\mathbf b$ của tờ giấy và một hướng $\mathbf n$ của cây bút. Pha ba hướng ấy với nhau thì tới được mọi điểm, mỗi điểm chỉ theo một cách, nên cả ba làm thành một cơ sở của không gian. Mà mọi cơ sở của một không gian đều có số vector bằng nhau (chương 5). Trong không gian $10$ chiều, một thế giới $W$ có $7$ chiều thì phần bù của $W$ có $3$ chiều. Cả hai đều không ai nhìn thấy, nhưng ta biết chúng rộng đến đâu. Thế còn những gì vuông góc với $W^\perp$? Mọi thứ trong $W$ đều như vậy, nên $W$ nằm gọn trong căn phòng đang hỏi. Mà căn phòng ấy có $10-3=7$ chiều, chẳng rộng hơn $W$. Vậy $W$ lấp đầy căn phòng, và căn phòng lại chính là $W$.

| Thế giới W | Phần bù của W | Số chiều |
|---|---|---|
| Tờ giấy | Đường thẳng của cây bút | 2 + 1 = 3 |
| Đường thẳng của cây bút | Tờ giấy | 1 + 2 = 3 |
| Chỉ một điểm 0 | Cả không gian | 0 + 3 = 3 |
| Bảy trong mười chiều | Ba chiều | 7 + 3 = 10 |

## Hai bức tường

"Bức tường sau với bức tường bên," Oliver nói vọng ra từ gầm tủ sách, nơi cậu đang lục tìm cây bút. "Chúng cũng vuông góc, vậy chúng là phần bù của nhau."

Nửa đầu câu ấy thì người thợ xây nào cũng đồng ý. Nhưng $2+2$ là $4$, mà thư viện chỉ có $3$ chiều. Alice miết ngón tay dọc theo góc tường, từ sàn lên đến trần. Cạnh ấy nằm trong cả hai bức tường. Mũi tên dọc theo cạnh vừa thuộc bức này vừa thuộc bức kia, mà mũi tên khác $\mathbf 0$ thì không bao giờ vuông góc với chính mình. Vậy hai bức tường không phải là phần bù của nhau. Phần bù của bức tường sau chỉ có một hướng, hướng đâm thẳng từ tường ra giữa phòng.

![Hình 4. Hai bức tường có chung một cạnh nên không phải là phần bù của nhau. Phần bù của bức tường sau chỉ là một đường thẳng.](figs/04-vi.svg)

## Điều mà ma trận không nghe thấy

Alice xếp hai phép thử của mình vào một ma trận, mỗi phép thử một hàng, rồi viết tổng của chúng làm hàng thứ ba:

$$A=\begin{pmatrix}2&-1&0\\0&1&-1\\2&0&-1\end{pmatrix}$$

Nhân $A$ với $\mathbf x$ tức là hỏi $\mathbf x$ ba câu ấy. Hỏi con ruồi thì được $(3;3;6)$. Hỏi mũi tên bút chì thì được $(0;0;0)$, vì cô đã chọn cây bút đúng như thế. Còn hỏi riêng phần nằm trên giấy, $(2;1;-2)$, thì lại được $(3;3;6)$.

![Hình 5. Ma trận trả lời con ruồi và phần của con ruồi trên giấy y như nhau.](figs/05-vi.svg)

Trong ngôi nhà bốn phòng (chương 5), mỗi phòng là một không gian con. Tất cả những gì pha được từ các hàng gọi là **không gian hàng**, còn tất cả những gì bị đưa về $\mathbf 0$ gọi là **không gian nghiệm**. Hãy đọc phương trình $A\mathbf x=\mathbf 0$ từng hàng một. Phương trình nói rằng $\mathbf x$ vuông góc với hàng thứ nhất, vuông góc với hàng thứ hai, vuông góc với hàng thứ ba. Vậy $\mathbf x$ vuông góc với mọi thứ pha được từ các hàng. Với ma trận nào cũng thế, không gian nghiệm là phần bù trực giao của không gian hàng, vì chính phương trình nói như vậy. Phần nào của $\mathbf x$ vuông góc với mọi câu hỏi thì ma trận quên, và chỉ quên phần ấy.

Hai căn phòng còn lại ở phía các câu trả lời. Một phòng là **không gian cột**, gồm những gì pha được từ các cột, và đó chính là những câu trả lời $A\mathbf x$ có thể xảy ra. Ở đây cũng có một góc vuông. Câu hỏi thứ ba là tổng của hai câu đầu, nên bộ ba câu trả lời nào cũng phải có $b_1+b_2=b_3$. Đó chính là một góc vuông: $\mathbf b$ phải vuông góc với $(1;1;-1)$. Các bội số của $(1;1;-1)$ là căn phòng thứ tư, gồm những bộ ba vuông góc với mọi cột. Các cột của $A$ là các hàng của ma trận chuyển vị $A^{\mathsf T}$, nên căn phòng này là không gian nghiệm của $A^{\mathsf T}$, viết là $N(A^{\mathsf T})$.

Ngoài góc vuông ấy, $\mathbf b$ không phải chịu điều kiện nào thêm. Các bộ ba vuông góc như thế làm thành một mặt phẳng, $3-1=2$ chiều. Hai cột $(2;0;2)$ và $(-1;1;0)$ nằm trong mặt phẳng này và chỉ về hai hướng khác nhau, nên pha chúng với nhau là lấp đầy cả mặt phẳng. Vậy chỉ một phép tính nhỏ là biết phương trình $A\mathbf x=\mathbf b$ có nghiệm hay không. Với $(3;3;6)$ ta được $3+3-6=0$, có nghiệm. Với $(3;3;7)$ ta được $-1$, khỏi mất công tìm.

![Hình 6. Bốn căn phòng đứng thành hai cặp, cặp nào cũng vuông góc và lấp đầy không gian của mình.](figs/06-vi.svg)

## Con đường đã đi

![Hình 7. Từ hai lần thử đến bốn căn phòng của một ma trận.](figs/07-vi.svg)

Hóa ra kể hết được, mà danh sách lại ngắn. Bên ngoài một tờ giấy chỉ có thêm một hướng mới, hướng của cây bút, rồi đến những gì pha được từ hướng ấy và tờ giấy. Oliver cuối cùng cũng tìm thấy cây bút, kèm theo hai cây khác và một chiếc bánh quy. Cậu dựng bút trên bàn theo hướng $(1;2;2)$, áp ê ke dọc mép giấy rồi áp theo đường cắt ngang, cả hai lần đều khít. Cậu phải giữ tay, vì vật gì vuông góc với mặt bàn dốc thì không tự đứng được. Chuyện cược được phân xử công bằng: Oliver thua ở cây bút thứ nhất, thắng ở cây bút thứ hai, nên cậu được ăn nửa bữa tối, còn nửa có con cá thì về phần mèo Euclid, kẻ đã tìm ra chỗ sai.

Con ruồi thì đã bay ra cửa sổ. Từ đó nhìn thấy con đường cũ và tháp đồng hồ, cái tháp không đứng sát đường mà lùi vào trong cánh đồng. Phần của con ruồi trên tờ giấy là điểm ngay dưới con ruồi, nếu coi tờ giấy là mặt đất. Đó có phải cũng là điểm gần con ruồi nhất không? Còn trên con đường kia, điểm nào gần tháp nhất, nếu ta không muốn thử từng hòn đá một?

## Bí mật toán học

> Cho $W$ là một không gian con của $\mathbb R^n$. **Phần bù trực giao** của $W$ là
>
> $$W^\perp=\{\mathbf x\in\mathbb R^n:\ \langle\mathbf x,\mathbf w\rangle=0\ \text{với mọi}\ \mathbf w\in W\}$$
>
> **Phép thử:** nếu $\mathbf w_1,\dots,\mathbf w_k$ sinh ra $W$ thì chỉ cần thử $\langle\mathbf x,\mathbf w_i\rangle=0$ với từng $i$.
>
> **Chỉ một cách:** mỗi $\mathbf x\in\mathbb R^n$ viết được thành $\mathbf w+\mathbf z$ với $\mathbf w\in W$ và $\mathbf z\in W^\perp$, và chỉ theo một cách duy nhất.
>
> **Số chiều:** $\dim W+\dim W^\perp=n$, và $(W^\perp)^\perp=W$.
>
> **Bốn căn phòng:** với ma trận $A$ có $m$ hàng và $n$ cột, $N(A)=C(A^{\mathsf T})^\perp$ trong $\mathbb R^n$, và $N(A^{\mathsf T})=C(A)^\perp$ trong $\mathbb R^m$. Vì thế $A\mathbf x=\mathbf b$ có nghiệm khi và chỉ khi $\mathbf b$ vuông góc với mọi $\mathbf y$ thỏa mãn $A^{\mathsf T}\mathbf y=\mathbf 0$.

Dấu $\in$ đọc là "thuộc", còn dấu ngoặc nhọn đọc là "tập hợp mọi $\mathbf x$ có tính chất này". Các vector "sinh ra" $W$ khi những gì pha được từ chúng lấp đầy $W$. $C(A)$ là căn phòng gồm mọi thứ pha được từ các cột, $C(A^{\mathsf T})$ cũng vậy với các hàng, $N(A)$ và $N(A^{\mathsf T})$ là không gian nghiệm của hai ma trận, còn $\dim$ là số chiều.

## Sổ tay của Alice

| Ý chính | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Phần bù trực giao | Đường thẳng của cây bút trên tờ giấy | Gọi tên những gì vuông góc với cả một thế giới |
| Thử trên các vector sinh | Ê ke áp vào hai đường cắt nhau | Thay vô số lần thử bằng vài lần |
| Chỉ một cách tách | Đi bộ trên giấy, rồi leo theo cây bút | Tách mọi vector làm hai |
| Số chiều | 2 + 1 = 3 | Biết độ rộng của thứ không nhìn thấy |
| Không gian hàng và không gian nghiệm | Ma trận không nghe thấy phần bút chì | Biết ma trận quên điều gì |
| Không gian cột và phần bù | Bộ ba câu trả lời có $b_1+b_2=b_3$ | Biết phương trình có nghiệm hay không |

## Thử nghĩ xem

1. Trong mặt phẳng, $W$ là đường thẳng theo hướng $(1;1)$. $W^\perp$ là gì? Hãy tách $(4;1)$ thành hai phần.
2. Trong không gian $5$ chiều, có thể có hai mặt phẳng mà mọi mũi tên của mặt này vuông góc với mọi mũi tên của mặt kia không? Chúng có thể là phần bù của nhau không?
3. Một ma trận có hai hàng $(1;0;-1)$ và $(1;1;1)$. Ma trận ấy đưa những mũi tên nào về $\mathbf 0$?

::: {.answers}
**Lời giải.** 1. Đường thẳng theo hướng $(1;-1)$. Hỏi hướng $(1;1)$ ta được $5/2$, nên phần nằm trên $W$ là $(2{,}5;\ 2{,}5)$, phần còn lại là $(1{,}5;\ -1{,}5)$. 2. Có, chẳng hạn mặt phẳng của hai hướng đầu và mặt phẳng của hai hướng tiếp theo. Nhưng chúng không thể là phần bù của nhau, vì $2+2$ mới được $4$, còn thiếu hướng thứ năm. 3. Những mũi tên vuông góc với cả hai hàng. Từ $x_1=x_3$ và $x_1+x_2+x_3=0$ ta được các bội số của $(1;-2;1)$.
:::

## Ghi chú lịch sử

**Lá thư cho cậu bé lên mười.** Khoảng năm 1391, nhà thơ Geoffrey Chaucer viết một cuốn sách về cái astrolabe, dụng cụ đo bầu trời, cho con trai là Lewis, lúc ấy lên mười và mới biết chút ít tiếng La-tinh. Trong sách, cậu bé được dặn treo một quả dọi trên sợi dây cao quá đầu, sao cho dây dọi rủ "evene perpendiculer", nghĩa là thẳng góc, ở giữa cực của bầu trời và mắt mình. Đó là lần đầu tiên người ta thấy chữ này trong tiếng Anh. Dây dọi tìm ra hướng vuông góc với mặt đất bằng phẳng. Còn với một mặt bàn dốc thì phải thử hai lần ngay trên mặt bàn.

*Nguồn: G. Chaucer, "A Treatise on the Astrolabe", W. W. Skeat biên tập, Project Gutenberg; J. Miller, "Earliest Known Uses of Some of the Words of Mathematics", chữ cái P, MacTutor.*

**Hai phòng bên này, hai phòng bên kia.** Gilbert Strang, người dạy đại số tuyến tính nhiều năm ở MIT, kể chuyện một ma trận thành chuyện của bốn không gian con, hai ở $\mathbb R^n$ và hai ở $\mathbb R^m$. Ông chia câu chuyện làm ba phần. Phần đầu đếm số chiều. Phần hai cho biết phòng nào vuông góc với phòng nào, phần ba chọn cho chúng những cơ sở tốt nhất. Alice và Oliver vừa đi hết hai phần đầu. Phần ba đợi ở chương 13.

*Nguồn: G. Strang, "The Four Fundamental Subspaces: 4 Lines", Học viện Công nghệ Massachusetts.*
