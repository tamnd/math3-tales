---
title: Trước hai đêm
form: 2
quote: "Tôi có trễ đâu. Tôi đến sớm đấy chứ: tàu thì người ta còn đang tính xem nó trễ bao lâu."
by: "Bác đánh xe, trên sân ga"
---

Mười chín đứa trẻ cần bốn chiếc ghế băng, và bốn chiếc ghế băng cần một cỗ xe. Bác đánh xe mang theo một tờ giấy. Trên giấy ghi: ghế băng bốn, bánh mì mứt năm mươi bảy, địa điểm, và sau hai chữ "địa điểm" chẳng có gì cả.

Hôm ấy vẫn là thứ Hai. Sáng thứ Tư, lớp nhỏ nhất của trường muốn ăn sáng cạnh một dấu chân cọp còn mới. Ghế băng phải lên đường từ tờ mờ sáng mai, trước khi có ai nhìn được qua kính viễn vọng. Bác đánh xe cần một cái tên ngay bây giờ, mà từ bây giờ đến dấu chân sáng thứ Tư còn những hai đêm.

Một đêm thì xảy ra được những gì, bác đã biết, vì cái bảng mới đang treo trên tường tháp. Sau một đêm ở khu vườn, con cọp ở lại đó với xác suất $\frac12$, và sang mỗi nơi trong bốn nơi kia với xác suất $\frac18$. Từ quán trà, gác diều, vườn quả hay bến phà, nó về khu vườn với xác suất $\frac13$, và sang mỗi nơi trong hai nơi kề bên trên vòng cũng với xác suất $\frac13$. Sáng nay dấu chân ở khu vườn.

![Hình 1. Thứ Hai thì đã biết. Mỗi đường là một bước có thể xảy ra, còn câu hỏi thì nằm ở bên phải.](figs/01-vi.svg)

"Đêm nay ở khu vườn là một nửa," Oliver nói, "rồi đêm mai lại khu vườn là một nửa của một nửa. Vậy sáng thứ Tư là một phần tư. Còn ba phần tư là nó ở chỗ khác, cháu thì cháu không chở bốn cái ghế đi vì một phần tư đâu."

## Con cọp có thể ra ngoài rồi lại về

Alice nhìn các đường trong hình. Oliver mới đi theo có một đường, đường chạy thẳng ở trên cùng. Nhưng đêm nay con cọp cũng có thể rời khu vườn rồi đêm mai quay về. Đêm ở giữa, nó có thể ghé quán trà hay bất kỳ nơi nào khác, và đến thứ Tư thì nhìn dấu chân chẳng ai biết được hôm thứ Ba nó đã ở đâu.

Cô viết ra từng đường về khu vườn, theo nơi ghé ở giữa:

| Thứ Ba ở | thứ Hai sang thứ Ba | thứ Ba sang thứ Tư | cả hai |
|---|:---:|:---:|:---:|
| khu vườn | 1/2 | 1/2 | 1/4 |
| quán trà | 1/8 | 1/3 | 1/24 |
| gác diều | 1/8 | 1/3 | 1/24 |
| vườn quả | 1/8 | 1/3 | 1/24 |
| bến phà | 1/8 | 1/3 | 1/24 |

Trong mỗi hàng cô nhân, vì cả hai bước đều phải xảy ra. Năm hàng loại trừ nhau, vì hôm thứ Ba con cọp chỉ ở một nơi. Vậy cô được phép cộng chúng lại:

$$\tfrac14+4\cdot\tfrac1{24}=\tfrac5{12}$$

Oliver đã tìm ra hàng đầu và bỏ rơi bốn hàng kia. Hai bạn tính cho vườn quả cũng theo cách ấy. Ở lại khu vườn một đêm rồi sang vườn quả: $\frac12\cdot\frac18=\frac1{16}$. Qua gác diều: $\frac18\cdot\frac13=\frac1{24}$, qua bến phà cũng vậy. Qua quán trà thì không có đường, và đã ở vườn quả thì không ở lại được đêm nữa. Tổng là $\frac7{48}$. Ba nơi kia trên vòng cũng có con số ấy, vì từ nơi nào trên vòng nhìn ra, bản đồ cũng giống nhau. Và $\frac5{12}+4\cdot\frac7{48}=1$, nên không thiếu gì cả.

![Hình 2. Bên trái: năm đường dẫn về khu vườn. Bên phải: chỉ có ba đường dẫn đến vườn quả.](figs/02-vi.svg)

"Khu vườn ạ," Alice nói với bác đánh xe. Bác ghi vào sau hai chữ "địa điểm", nhấm đầu bút chì, rồi hỏi năm phần mười hai có nhiều không. Nhiều hơn gấp đôi bất kỳ nơi nào khác. Nhưng cũng chưa được một nửa, và cô nói luôn cho bác biết điều đó.

## Một hàng, một cột

Rồi Alice để ý xem cây bút chì của mình vừa làm gì. Để tính cho khu vườn, ngòi bút lần dọc hàng đầu của bảng, nơi ghi đêm nay con cọp có thể sang những đâu. Cùng lúc đó ngòi bút lần xuống theo cột đầu, nơi ghi xác suất từ mỗi chỗ ghé ở giữa về khu vườn. Cô nhân từng đôi số tương ứng rồi cộng lại. Với vườn quả thì vẫn hàng ấy, nhưng đi với cột của vườn quả.

Ai đã đọc cuốn sách về đại số tuyến tính thì từng thấy cách tính này. Nó gọi là tích của hai bảng (hai ma trận), và ở đây bảng được nhân với chính nó. Bảng cho một đêm là $P$, vậy bảng cho hai đêm là $P\cdot P$, viết là $P^2$.

![Hình 3. Một hàng của bảng thứ nhất và một cột của bảng thứ hai làm thành một ô của tích.](figs/03-vi.svg)

Bà Murloda muốn có cả bảng để treo tường. Cho gọn, hai bạn quy đồng mọi số về mẫu 144:

| Hai đêm, tử số khi mẫu là 144 | khu vườn | quán trà | gác diều | vườn quả | bến phà |
|---|---:|---:|---:|---:|---:|
| **từ khu vườn** | 60 | 21 | 21 | 21 | 21 |
| **từ quán trà** | 56 | 38 | 6 | 38 | 6 |
| **từ gác diều** | 56 | 6 | 38 | 6 | 38 |
| **từ vườn quả** | 56 | 38 | 6 | 38 | 6 |
| **từ bến phà** | 56 | 6 | 38 | 6 | 38 |

Oliver từng xung phong làm một mình cho nhanh. "Bình phương thì là bình phương," cậu nói. Cậu lấy cái bảng cũ và bình phương từng số trong đó. Bà Murloda vốn không tin hàng nào mà bà chưa cộng thử. Bà đặt ngòi bút dưới hàng đầu. Một phần tư với bốn lần $\frac1{64}$ là $\frac5{16}$. Bà nhìn cậu qua vành kính và hỏi: thế mười một phần mười sáu còn lại thì con cọp ở đâu? Oliver ra đứng bên cửa sổ. Cậu nhìn khắp thành phố mà không thấy chỗ nào cho nó.

Cậu sai ở đâu? Với khu vườn, bình phương của cậu là $\frac14$, tức là đường đầu tiên trong năm đường, còn thiếu bốn đường kia. Với vườn quả, bình phương của cậu là $\frac1{64}$ và chẳng ứng với đường nào, vì nó đi bước từ khu vườn sang vườn quả hai lần liền. Cứ cộng thử cả hàng là lộ ngay những chỗ sai như thế.

::: {.verse}
**Mười một phần mười sáu**

| Ô nào cũng lấy bình phương,
| treo lên, bà cộng, bà thương, bà cười:
| "Năm phần có mặt, cháu ơi,
| thế mười một nữa cọp ngồi ở đâu?"
|
| Tìm trong cồng, ngó gầm sâu,
| mở nồi, nhấc ấm, dưới cầu thang cao.
| Nó đi bốn ngả vòng vào,
| cháu đem bỏ sót, lẽ nào cọp bay!
:::

## Bốn đêm là hai lần hai đêm

Giờ thì nguyện vọng của thầy hiệu trưởng cũng leo lên tới nơi. Nếu thứ Tư suôn sẻ, các lớp khác cũng muốn đến, vào thứ Sáu. Tức là bốn đêm kể từ thứ Hai này.

Có phải vẽ hết mọi đường đi với ba nơi ghé ở giữa không? Với mỗi đích có tới $5\cdot5\cdot5=125$ đường. Nhưng bốn đêm là hai đêm rồi thêm hai đêm nữa. Ở giữa, sáng thứ Tư, con cọp ở một trong năm nơi. Bảng cho nửa đầu đã treo trên tường, và bảng cho nửa sau cũng chính là bảng ấy, vì quy tắc không hỏi hôm nay thứ mấy, cũng không hỏi trước đó có gì. Thế là lại chỉ cần một hàng và một cột. Hàng của khu vườn có $60$ và bốn lần $21$. Cột đầu có $60$ và bốn lần $56$. Mà $\frac{56}{144}$ chính là $\frac7{18}$:

$$\tfrac5{12}\cdot\tfrac5{12}+4\cdot\tfrac7{48}\cdot\tfrac7{18}=\tfrac{173}{432}\approx0{,}400$$

Tổng quát, muốn đi $m+n$ đêm thì ta dừng ở giữa, sau $m$ đêm, rồi cộng qua mọi nơi mà con cọp có thể đang đứng. Viết bằng công thức là $P^{m+n}=P^m\cdot P^n$. Công thức này mang tên Chapman và Kolmogorov.

Alice tò mò lập một danh sách. Đây là xác suất gặp con cọp ở khu vườn, trước hết khi dấu chân thứ Hai ở khu vườn, rồi khi dấu chân thứ Hai ở quán trà:

| Sau | 1 đêm | 2 đêm | 3 đêm | 4 đêm |
|---|---:|---:|---:|---:|
| Xuất phát từ khu vườn | 0,5000 | 0,4167 | 0,4028 | 0,4005 |
| Xuất phát từ quán trà | 0,3333 | 0,3889 | 0,3981 | 0,3997 |

![Hình 4. Xác suất của khu vườn sau một đến bốn đêm, với hai nơi xuất phát. Thang đo bắt đầu từ 0,30.](figs/04-vi.svg)

Hai hàng chạy lại gần nhau. Đến thứ Sáu thì cái tên của ngày thứ Hai gần như chẳng còn quan trọng nữa. Ta sẽ trở lại chuyện này ở truyện 12.7.

## Khi không biết nó xuất phát từ đâu

"Thế nếu bà không nhìn thấy dấu chân thì sao?" bà Murloda hỏi. Bà giở lại một ngày tháng Ba. Sáng hôm ấy kính viễn vọng bị ướt, và bà chỉ ghi được: "gác diều hoặc vườn quả, bên nào cũng như bên nào".

Khi ấy nơi xuất phát cũng được ghi bằng một hàng gồm năm xác suất, $(0;\ 0;\ \frac12;\ \frac12;\ 0)$. Xác suất của mỗi nơi vào sáng hôm sau lại là một tổng qua mọi nơi mà từ đó con cọp có thể tới. Khu vườn nhận $\frac12\cdot\frac13$ từ gác diều và $\frac12\cdot\frac13$ từ vườn quả, cộng lại là $\frac13$. Quán trà chỉ kề gác diều, nên nó nhận $\frac12\cdot\frac13=\frac16$. Đó là tích của hàng này với bảng, và hàng đứng bên trái:

$$\bigl(0;\ 0;\ \tfrac12;\ \tfrac12;\ 0\bigr)\cdot P=\bigl(\tfrac13;\ \tfrac16;\ \tfrac16;\ \tfrac16;\ \tfrac16\bigr)$$

Với $n$ đêm thì nhân với bảng $n$ lần.

## Với con phà thì không được

Oliver vẫn còn cuốn sổ con phà từ buổi sáng, và cậu muốn tặng người lái phà một cái bảng cho nửa tiếng. Trong mười lăm phút, từ bờ phố phà chắc chắn ra tới giữa sông, còn từ giữa sông thì tới một trong hai bờ, mỗi bờ chừng một nửa số lần. Cậu nhân, lần này nhân đúng cách, và được kết quả: phà đang ở bờ phố thì nửa tiếng sau lại ở bờ phố với xác suất $\frac12$, và ở bờ kia với xác suất $\frac12$.

Người lái phà đọc xong thì hỏi mình làm sai chỗ nào, vì lần nào ông cũng ở bờ kia cả.

Ông chẳng làm gì sai. Ở bước thứ hai, Oliver đã dùng hàng "giữa sông" như thể phà từ đâu tới cũng vậy. Với con cọp thì được phép, vì nó có tính chất Markov. Còn con phà ở giữa sông thì nhớ mình đang đi chiều nào. Bảng thì lúc nào cũng nhân được, nhưng chỉ với xích Markov ta mới tin được kết quả.

![Hình 5. Nửa tiếng sau khi rời bờ phố. Tích hai bảng nói một nửa và một nửa. Còn phà thì lần nào cũng ở bờ kia.](figs/05-vi.svg)

## Con đường đã đi

![Hình 6. Từ một đêm đến nhiều đêm.](figs/06-vi.svg)

Bảy giờ sáng thứ Tư, màn sương hít vào một hơi. Bốn chiếc ghế băng đứng trong khu vườn, và mười chín đứa trẻ đứng trên ghế băng, vì cỏ ướt. Chúng tìm dấu chân dưới từng bụi cây. Rồi từ trên tháp có một bàn tay vẫy, và bàn tay ấy chỉ về phía nam. Con cọp đã ở vườn quả.

Chẳng ai tính sai. Nếu phải chọn một nơi trước hai đêm thì khu vườn là nơi tốt nhất, vậy mà trong mười hai lần nó vẫn trật bảy. Một cô bé đọc to dòng chữ vẫn treo trên cổng khu vườn từ nãy đến giờ: "Con cọp có lẽ không ở đây." Rồi cả lớp ăn bánh mì mứt, và gửi về cho thầy hiệu trưởng một mẩu vỏ bánh.

::: {.verse}
**Bữa sáng trong vườn**

| Hai đêm nữa cọp về đâu?
| Quanh hay thẳng, tính từ đầu, cộng vào.
| Khu vườn xác suất đứng cao,
| ghế băng, mứt đỏ, ồn ào kéo ra.
| Cỏ còn ướt đẫm sương sa,
| cọp nằm vườn quả, cách ta bờ rào.
| Bảng không sai. Có làm sao:
| bánh mì còn đó, ngồi vào mà ăn!
:::

Cô bé vẫn nhìn tấm biển, rồi kể rằng anh trai mình biết hết về con cọp. Anh ấy biết chắc là nó chỉ ra vườn quả vào thứ Tư, và thứ Năm thì không thể nào có nó ở đó.

Alice định nói rằng chuyện ấy vô lý. Rồi cô nghĩ đến một chiếc đồng hồ, và không còn chắc lắm. Có khi nào một cuộc đi chỉ tới được vài nơi vào những ngày nhất định, thậm chí chẳng bao giờ tới?

## Bí mật toán học

> Cho $P$ là ma trận chuyển của một xích Markov. Bảng cho $n$ đêm là $P^n$, tích của $n$ thừa số $P$:
>
> $$\mathbb P(X_n=j\mid X_0=i)=P^n(i,j).$$
>
> **Hai bước:** $P^2(i,j)=\sum_kP(i,k)\,P(k,j)$, trong đó $k$ chạy qua mọi nơi ghé ở giữa.
>
> **Phương trình Chapman-Kolmogorov:** $P^{m+n}(i,j)=\sum_kP^m(i,k)\,P^n(k,j)$ với mọi $m,n\ge0$. Ở đây $P^0$ là bảng có số $1$ trên đường chéo chính và số $0$ ở các ô khác.
>
> **Xuất phát ngẫu nhiên:** nếu hàng $\mu$ gồm các xác suất $\mu(i)=\mathbb P(X_0=i)$, thì hàng xác suất của $X_n$ là $\mu P^n$.

Cách đọc các ký hiệu: $P^n(i,j)$ là số nằm ở hàng $i$, cột $j$ của bảng $P^n$. Đó không phải là lũy thừa bậc $n$ của số $P(i,j)$. Dấu $\sum_k$ nghĩa là "cộng lại, mỗi nơi $k$ một lần". Chữ Hy Lạp $\mu$, đọc là "muy", là một hàng xác suất có tổng bằng $1$.

Lý do của công thức thứ hai là công thức xác suất toàn phần ở Chương 2. Ta chia theo nơi $k$ mà con cọp đứng sau $m$ bước. Từ $k$, cuộc đi khởi hành lại từ đầu, nhờ tính chất Markov, và thừa số $P^n(k,j)$ là từ đó mà ra.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Cộng qua nơi ghé ở giữa | Năm đường về khu vườn | Nhìn trước hai đêm |
| Tích của hai bảng | Một hàng, một cột | Tính cho mọi nơi cùng một lúc |
| Tổng của một hàng | Mười một phần mười sáu con cọp | Phát hiện ngay chỗ sai |
| Chapman-Kolmogorov | Bốn đêm là hai lần hai đêm | Đi một bước nhiều đêm |
| Hàng xuất phát | "Gác diều hoặc vườn quả" | Tính tiếp dù chưa biết nơi xuất phát |

## Thử nghĩ xem

1. Sáng nay dấu chân ở quán trà. Vì sao hai đêm nữa, vườn quả lại có xác suất lớn hơn hẳn gác diều, tuy gác diều ở gần hơn? Hãy nhìn vào các đường đi.
2. Trong bảng cho hai đêm, hàng của quán trà và hàng của vườn quả giống hệt nhau. Vì sao?
3. Cần bao nhiêu phép nhân bảng để đi được mười sáu đêm?

::: {.answers}
**Lời giải.** 1. Đến vườn quả có ba đường: qua khu vườn với $\frac13\cdot\frac18=\frac1{24}$, qua gác diều với $\frac19$ và qua bến phà với $\frac19$. Cộng lại là $\frac{19}{72}$. Đến gác diều thì chỉ có một đường qua khu vườn, với $\frac1{24}=\frac3{72}$. Nếu đêm đầu con cọp sang thẳng gác diều thì đêm sau nó không ở lại đó được. Còn nếu nó sang bến phà thì gác diều nằm ở phía đối diện, một đêm không tới. 2. Từ cả hai nơi, đêm đầu dẫn đến khu vườn, gác diều hoặc bến phà, mỗi nơi $\frac13$. Sau một đêm các xác suất đã bằng nhau, nên từ đó trở đi cũng bằng nhau. 3. Bốn. Từ $P$ được $P^2$, từ đó được $P^4$, rồi $P^8$ và $P^{16}$. Một nghìn đêm thì chưa cần đến hai mươi phép nhân.
:::

## Ghi chú lịch sử

**Trên đường đến một cái hồ.** Mùa hè năm 1929, Andrei Kolmogorov và Pavel Aleksandrov đi thuyền xuôi sông Volga, rồi vượt dãy Kavkaz đến hồ Sevan ở Armenia. Ở đó Aleksandrov viết một cuốn sách về tô pô, còn Kolmogorov nghiên cứu những quá trình Markov mà trạng thái và thời gian đều liền mạch. Kết quả của ông được công bố năm 1931.

*Nguồn: MacTutor, "Andrey Nikolaevich Kolmogorov".*

**Người đi xe đạp.** Sydney Chapman nghiên cứu các chất khí, cực quang và từ trường của Trái Đất. Ông rất mê đạp xe. Năm 1939, ông phải đi từ Montreal đến dự một hội nghị khoa học ở Washington, và ông đã đến đó bằng xe đạp.

*Nguồn: MacTutor, "Sydney Chapman".*
