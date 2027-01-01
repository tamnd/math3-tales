---
title: Hai cái bát và một cái nút
form: 2
quote: "Hai bát bằng nhau rồi đấy. Muốn bấm nữa thì cứ bấm. Có bấm cũng thế thôi, mà tôi thì đói."
by: "Bác thợ lò"
---

Bác thợ lò để nhờ nắm đậu nấu canh trên bàn phòng vẽ, chỉ một lát thôi. Lúc bác xúc than xong quay lại, nắm đậu đã thành một cỗ máy.

Trang này để bạn tự tay làm lại những việc của cả chương. Mở đầu là hai cỗ máy bằng đậu, làm ngay trong bếp. Tiếp theo là năm cỗ máy, bạn phải bắt chúng im bằng càng ít nhân tử càng tốt. Sau cùng là chính Số Tám. Bạn cần hai cái bát, một nắm đậu và một cây bút chì. Thí nghiệm thứ hai và thứ ba còn chạy được trên màn hình.

## Phòng thí nghiệm

### Thí nghiệm thứ nhất: công thức của hai cái bát

Cú đẩy ở đây là hai con số: số hạt đậu trong bát trái và trong bát phải. Hãy bắt đầu với 10 và 4. Một nhịp là đổ chung hết đậu lại rồi chia đều ra hai bát.

| Số nhịp | Bát trái | Bát phải |
| --- | --- | --- |
| 0 | 10 | 4 |
| 1 | 7 | 7 |
| 2 | 7 | 7 |

Từ nhịp thứ hai chẳng còn gì thay đổi, và bắt đầu với số đậu nào cũng vậy. Hai nhịp cho kết quả như một nhịp, nên công thức là $x^2-x=x\,(x-1)$. Theo mục 5.5, cú đẩy có hai phần: $(10,4)=(7,7)+(3,-3)$. Phần đầu giữ nguyên, phần sau tắt ngay sau một nhịp. (Không ai bỏ được $-3$ hạt đậu vào bát, nhưng viết vào bảng thì được.)

![Hình 1. Một nhịp của cỗ máy thứ nhất: đổ chung lại, rồi chia đều.](figs/01-vi.svg)

Cỗ máy tiếp theo nhẹ tay hơn. Bỏ 32 hạt vào bát trái, để bát phải trống. Một nhịp là lấy ở mỗi bát ra một phần tư số đậu, lấy cả hai bên cùng lúc, rồi đổ phần vừa lấy sang bát kia. Trước khi làm, bạn đoán thử xem: sau mấy nhịp thì hai bát bằng nhau? Đoán xong, bạn làm ba nhịp rồi so với bảng dưới đây.

| Số nhịp | Bát trái | Bát phải | Hơn kém |
| --- | --- | --- | --- |
| 0 | 32 | 0 | 32 |
| 1 | 24 | 8 | 16 |
| 2 | 20 | 12 | 8 |
| 3 | 18 | 14 | 4 |

Nhịp sau thì phải dùng đến dao, vì 18 hạt không chia được làm bốn phần nguyên vẹn. Thôi, ta đi tìm công thức, và cứ làm như chưa hề biết trong bát có chuyện gì. Máy có hai mặt số nên bậc nhiều nhất là 2, vậy hãy tìm $x^2+bx+c$. Lấy số đọc sau hai nhịp, cộng $b$ lần số đọc sau một nhịp, cộng $c$ lần số lúc đầu thì phải được 0, ở bát trái cũng như ở bát phải:

$$20+24\,b+32\,c=0\qquad 12+8\,b+0\cdot c=0$$

Phương trình thứ hai cho $b$, rồi phương trình thứ nhất cho $c$. Hãy thử lại công thức với các nhịp 1, 2, 3, rồi tách thành hai nhân tử. Nhìn hai nhân tử ấy là biết hai bát có khi nào bằng nhau không.

![Hình 2. Số đậu trong hai bát của cỗ máy thứ hai. Đường đứt nét nằm ở số 16.](figs/02-vi.svg)

### Thí nghiệm thứ hai: càng ít nhân tử càng tốt

Dưới đây là năm cỗ máy, mỗi máy có ba mặt số. Bạn được dùng các nhân tử $x-1$, $x-2$ và $x-3$, mỗi nhân tử dùng bao nhiêu lần cũng được.

| Máy | Hàng 1 | Hàng 2 | Hàng 3 |
| --- | --- | --- | --- |
| 1 | $1,0,1$ | $0,1,0$ | $0,0,2$ |
| 2 | $1,1,0$ | $0,1,0$ | $0,0,2$ |
| 3 | $1,1,1$ | $0,1,0$ | $0,0,1$ |
| 4 | $1,1,0$ | $0,2,1$ | $0,0,3$ |
| 5 | $2,1,0$ | $1,2,0$ | $0,0,3$ |

*Với mỗi máy, cần ít nhất mấy nhân tử thì hộp ù im, và đó là những nhân tử nào? Hãy đoán trước, ghi cả năm câu trả lời ra giấy.*

::: {.play #fewest-factors}
![Hình 3. Máy 2 đã dùng x − 1 và x − 2. Vẫn còn một chỗ kêu ù ù.](figs/03-vi.svg)

Trên giấy: lấy mỗi số trên đường chéo chính trừ đi $c$, ta có ma trận của $x-c$. Nhân hai ma trận như thế với nhau. Nếu còn chỗ khác 0 thì nhân thêm một ma trận nữa. Với máy 2, hai ma trận của $x-1$ và $x-2$ có tích chỉ còn một số $-1$, ở giữa hàng trên cùng. Vậy hai nhân tử ấy chưa đủ.
:::

Máy im sau ba nhân tử thì hãy bớt đi một rồi thử lại, vì ta cần cách ngắn nhất.

### Thí nghiệm thứ ba: cú đẩy biết quay về

Không ai được mở Số Tám ra. Nhưng chỉ đứng ngoài thôi, bà họa viên cũng đã tìm được một nhịp làm gì với tám mặt số. Đó là quy tắc ở mục 5.5. Nếu các mặt số đang chỉ $d_1$ đến $d_8$ thì sau một nhịp chúng chỉ:

| Mặt số | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| chỉ | $d_2$ | $d_3$ | $0$ | $0$ | $-d_6$ | $d_5$ | $-d_8$ | $d_7-d_8$ |

*Hãy tìm một cú đẩy trở lại lần đầu sau đúng 3 nhịp, một cú sau đúng 4 nhịp và một cú sau đúng 12 nhịp. Có cú nào trở lại lần đầu sau 6 nhịp không? Hãy đoán trước.*

::: {.play #number-eight}
![Hình 4. Số Tám trước nhịp đầu tiên, với số 1 ở các mặt số 3, 5 và 7.](figs/04-vi.svg)

Trên giấy: viết tám con số thành một hàng, rồi theo bảng mà viết hàng tiếp theo ở dưới. Cú đẩy $0,0,1,0,1,0,1,0$ cho $0,1,0,0,0,1,0,1$, rồi $1,0,0,0,-1,0,-1,-1$. Chỉ cần thử các cú đẩy gồm số 0 và số 1 là đủ.
:::

## Câu đố

1. Tìm ước chung lớn nhất của $x^4+x^3+2x^2+x+1$ và $x^3-1$.
2. Trên đồng hồ hai giờ, $x^4+x^2+1$ không có nghiệm. Vậy nó có bất khả quy không?
3. Ma trận $A=\begin{pmatrix}0&1\\-2&3\end{pmatrix}$ có công thức $x^2-3x+2$. Hãy viết $A^{10}$ thành một số lần $A$ cộng một số lần $I$ mà không phải nhân mười lần. (Viết $x^{10}=q\cdot(x^2-3x+2)+ax+b$, rồi thay $x$ bằng hai nghiệm 1 và 2.)
4. Một cỗ máy có công thức ngắn nhất là $(x-1)(x+1)(x-2)$. Bác thợ lò cứ hai nhịp mới nhìn một lần, nên với bác, một nhịp là $T^2$. Công thức ngắn nhất của $T^2$ là gì?
5. Hai cỗ máy đặt cạnh nhau trong một cái hộp, không chạm vào nhau. Máy thứ nhất có công thức ngắn nhất $x^2-1$, máy thứ hai có $x^2-3x+2$. Công thức ngắn nhất của cả hộp là gì?
6. Cắt $\begin{pmatrix}5&4\\-1&1\end{pmatrix}$ thành $S$ và $N$, rồi tính lũy thừa bậc ba.
7. Oliver nói ba câu. (a) Hai máy cùng có ba mặt số và cùng công thức ngắn nhất thì các phòng của chúng rộng như nhau. (b) Một công thức làm máy im mà có số hạng tự do khác 0 thì máy có nghịch đảo. (c) Tổng của hai ma trận chéo hóa được thì chéo hóa được. Câu nào đúng?

::: {.answers}
**Lời giải.** 1. $x^2+x+1$. Đa thức thứ nhất là $(x+1)(x^3-1)+2\,(x^2+x+1)$, nên phần dư là $2\,(x^2+x+1)$. Ước chung lớn nhất được viết với hệ số đầu bằng 1, nên ta chia cho 2. Còn $x^3-1=(x-1)(x^2+x+1)$ thì chia hết. 2. Không. Nó bằng $(x^2+x+1)^2=x^4+2x^3+3x^2+2x+1$, vì ở đó 2 bằng 0, còn 3 bằng 1. Không có nghiệm thì chỉ đủ để kết luận khi bậc không quá 3. 3. Thay nghiệm vào thì tích với $q$ bằng 0. Vậy $ax+b$ phải bằng 1 khi $x=1$ và bằng 1024 khi $x=2$. Vậy $a=1023$, $b=-1022$ và $A^{10}=1023A-1022I$. 4. $(x-1)(x-4)$. Có ba phòng, trong đó $T$ nhân với 1, với $-1$ và với 2. Vậy $T^2$ nhân với 1, với 1 và với 4. Hai phòng đầu nhập thành một. 5. Là bội chung nhỏ nhất của $(x-1)(x+1)$ và $(x-1)(x-2)$, tức là $(x-1)(x+1)(x-2)$. 6. Đa thức đặc trưng là $x^2-6x+9=(x-3)^2$. Vậy $S=3I$ và $N=\begin{pmatrix}2&4\\-1&-2\end{pmatrix}$, với $N^2=0$. Lũy thừa bậc ba là $27I+27N=\begin{pmatrix}81&108\\-27&-27\end{pmatrix}$. 7. (a) sai: hai ma trận có đường chéo chính 2, 2, 3 và 2, 3, 3 đều có công thức $(x-2)(x-3)$. (b) đúng: chuyển số hạng tự do sang vế kia rồi chia, như ở mục 5.4. (c) sai: $\begin{pmatrix}1&1\\0&2\end{pmatrix}+\begin{pmatrix}1&0\\0&0\end{pmatrix}=\begin{pmatrix}2&1\\0&2\end{pmatrix}$.

*Hai cái bát.* $b=-\tfrac32$ và $c=\tfrac12$, nên công thức là $x^2-\tfrac32x+\tfrac12=(x-1)(x-\tfrac12)$. Lúc đầu ta có $(16,16)+(16,-16)$. Phần thứ nhất giữ nguyên. Phần thứ hai cứ mỗi nhịp lại còn một nửa, không bao giờ bằng 0. Vậy hai bát không khi nào bằng hẳn nhau.

*Năm cỗ máy.* Máy 1: $x-1$, $x-2$. Máy 2: $x-1$ hai lần, $x-2$. Máy 3: $x-1$ hai lần. Máy 4: cả ba nhân tử. Máy 5: $x-1$, $x-3$. Các máy 1, 4 và 5 chéo hóa được.

*Số Tám.* Muốn 3 nhịp thì chỉ đẩy vào mặt số 7 và 8, muốn 4 nhịp thì chỉ đẩy vào mặt số 5 và 6, muốn 12 nhịp thì đẩy vào cả hai cặp. Sau 6 nhịp thì không có cú nào. Qua sáu nhịp, mặt số 5 và 6 đổi dấu, nên muốn trở lại thì hai mặt số ấy phải bằng 0. Nhưng thế thì cú đẩy đã trở lại từ nhịp thứ 3 rồi. Còn cú đẩy nào có số khác 0 ở các mặt số từ 1 đến 4 thì chẳng bao giờ trở lại.
:::

## Sổ tay của cả chương

Bác thợ lò lấy lại được nắm đậu, thiếu đúng một hạt. Euclid thì ngồi nhìn ra cửa sổ. Alice ghi cả chương vào một trang giấy.

| Mục | Câu hỏi | Việc cần làm | Coi chừng |
| --- | --- | --- | --- |
| 5.1 | Tách một công thức thế nào? | Chia, rồi tìm ước chung lớn nhất | Tính theo hệ số, không theo giá trị |
| 5.2 | Thả cỗ máy vào công thức thế nào? | $x^k$ là $k$ nhịp, $c$ là $cI$ | Hai nhân tử khác 0 có thể cho tích 0 |
| 5.3 | Công thức ngắn nhất làm máy im là gì? | Với mỗi cú đẩy của một cơ sở, tìm tổng đầu tiên bằng 0, rồi lấy bội chung nhỏ nhất | Nhìn đường chéo chính thì chưa biết được |
| 5.4 | Công thức dài đến đâu? | $\det(xI-A)$, bậc nhiều nhất là $n$ | Tính định thức xong mới thế ma trận |
| 5.5 | Các phòng ở đâu? | Mỗi lũy thừa của một nhân tử bất khả quy cho một phòng | Số mũ không phải là bề rộng |
| 5.6 | Máy có phải chỉ biết nhân không? | Xem các nhân tử $x-c$ có khác nhau cả không | Nói rõ đang ở trên trường nào |
| 5.7 | Nếu không thì sao? | $S$ thì nhân, $N$ thì tắt | Công thức phải tách được, và $SN=NS$ |

::: {.verse}
**Ngồi ngoài cửa**

| Cửa phòng đóng kín, khỏi trông,
| Bấm, ghi, cộng lại bằng không thì thôi.
| Cắt công thức ấy làm đôi,
| Phần ai phòng nấy, chẳng đòi chen vai.
|
| Đẩy vào mặt số thứ hai,
| Đếm xem mấy nhịp, ngân dài hay im.
| Cần chi mở cửa đi tìm,
| Mèo bên cửa sổ lim dim biết rồi.
:::

![Hình 5. Cả chương trên một trang giấy. Bắt đầu bằng cách đẩy riêng từng mặt số, vì các cú đẩy ấy là một cơ sở.](figs/05-vi.svg)

## Cánh cửa tiếp theo

Buổi tối, bà họa viên treo ba tấm rèm trước Số Tám. Hai căn phòng thì nhắm mắt bà cũng vẽ được: trong một phòng, cú đẩy đi bốn nhịp là hết một vòng, trong phòng kia thì ba nhịp.

Trước tấm rèm rộng nhất, bà dừng lại, tay cầm một cây bút chì, tai gài một cây nữa. Ở đó công thức chỉ ghi $x\cdot x\cdot x$. Bà đẩy vào mặt số 3 rồi lắng nghe. Một nhịp, hai nhịp, ba nhịp, rồi im. Bà đẩy vào mặt số 4, và chỉ một nhịp là tắt.

![Hình 6. Tiếng nghe được sau tấm rèm thứ nhất. Cú đẩy vào mặt số 3 kêu lâu hơn cú đẩy vào mặt số 4.](figs/06-vi.svg)

"Ba lần đều một nhân tử ấy," Alice nói, "mà cũng chỉ một căn phòng ấy." Một nhân tử đứng trong công thức đến ba lần. Trong phòng của nó có gì, và vì sao phải mất ba nhịp?
