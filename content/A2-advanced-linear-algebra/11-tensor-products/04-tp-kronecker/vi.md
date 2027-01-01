---
title: Hai cây kim chung một trục
form: 2
quote: "Đồng hồ của vợ tôi chạy chậm, đồng hồ của tôi chạy nhanh. Mỗi năm hai vợ chồng cùng đúng giờ được hai bận."
by: "Một ông khách trên toa tàu"
---

Ông giữ quầy mở gói, đặt mỗi cây kim lên một khay rồi lịch sự chờ hai cây kim tự giới thiệu. Chờ mãi không được, ông đành tự đi lấy giấy kẻ ô. Kim thì không có bộ số bên trong như cái túi. Nhưng cây kim nào cũng có tấm biển, và hai tấm biển nằm ngay trong hai gói hàng.

$$A=\begin{pmatrix}0&-1\\1&0\end{pmatrix}\qquad B=\begin{pmatrix}0&-1\\1&-1\end{pmatrix}$$

Cây kim thứ nhất quay một phần tư vòng. Cây kim thứ hai đưa $(1;\ 0)$ đến $(0;\ 1)$, rồi đến $(-1;\ -1)$, rồi về lại $(1;\ 0)$. Mỗi nhịp là một lần dùng tấm biển. Kim thứ nhất về chỗ cũ sau $4$ nhịp, kim thứ hai sau $3$ nhịp.

![Hình 1. Mũi tên (1; 0) đi tới đâu sau từng nhịp: kim thứ nhất có bốn chỗ, kim thứ hai có ba chỗ.](figs/01-vi.svg)

Lắp chung một trục thì cả hai cùng đi một nhịp trong cùng một lúc. Bao giờ thì cỗ máy ghép về chỗ cũ lần đầu tiên? Oliver bảo sau bảy nhịp, vì $4+3=7$, và cậu sẵn sàng cược một chiếc bánh ngọt. Nhưng trước hết phải biết cỗ máy ghép làm gì với một tấm phiếu đã.

## Mỗi kim lo một nửa

Ta lấy lại cặp túi của truyện 11.1, bên trái là $(2;\ 3)$, bên phải là $(6;\ 1)$. Kim thứ nhất làm việc với túi trái, kim thứ hai làm việc với túi phải, không bên nào ngó sang bên nào:

$$\begin{gathered}A\,(2;\ 3)=(-3;\ 2)\qquad B\,(6;\ 1)=(-1;\ 5)\\[4pt]\begin{pmatrix}12&2\\18&3\end{pmatrix}\ \longrightarrow\ \begin{pmatrix}3&-15\\-2&10\end{pmatrix}\end{gathered}$$

Bảng bên trái là tấm phiếu cũ, bảng bên phải là phiếu của hai chiếc túi mới. Nhưng tấm phiếu không nhớ mình đến từ hai túi nào, và phần lớn các bảng còn chẳng đến từ một cặp nào cả. Liệu cỗ máy có đi thẳng được từ bảng cũ sang bảng mới không?

Lời hứa trên tường trả lời là có. Quy tắc "xoay túi trái bằng $A$, xoay túi phải bằng $B$, rồi viết phiếu" là tuyến tính theo từng túi. Vì thế có đúng một ánh xạ tuyến tính trên các bảng làm được việc ấy. Ta gọi ánh xạ đó là $A\otimes B$, và với mỗi cặp thì kết quả đúng như ta muốn:

$$(A\otimes B)(\mathbf v\otimes\mathbf w)=A\mathbf v\otimes B\mathbf w$$

Ánh xạ tuyến tính thì có tấm biển. Để viết tấm biển ấy, ta đọc mỗi bảng theo từng hàng thành một cột bốn số, như văn phòng tầng trên vẫn làm. Con số ở ô $(j,l)$ của bảng cũ đi vào ô $(i,k)$ của bảng mới bằng cách nào? Nửa trái đi từ $j$ tới $i$ và được nhân với số $a_{ij}$ của $A$. Nửa phải đi từ $l$ tới $k$ và được nhân với $b_{kl}$. Vậy tấm biển lớn chứa các số $a_{ij}b_{kl}$. Nói cách khác, ở chỗ của mỗi số $a_{ij}$ trong $A$, ta đặt cả tấm biển $B$ đã nhân với $a_{ij}$.

$$\begin{pmatrix}0\cdot B&-1\cdot B\\1\cdot B&0\cdot B\end{pmatrix}=\begin{pmatrix}0&0&0&1\\0&0&-1&1\\0&-1&0&0\\1&-1&0&0\end{pmatrix}$$

Áp hàng đầu vào cột $12;\ 2;\ 18;\ 3$ thì được $3$. Hàng thứ hai cho $-18+3=-15$, hàng thứ ba cho $-2$, hàng cuối cho $12-2=10$. Đó đúng là bảng mới, mà chẳng ai phải hỏi đến hai chiếc túi.

![Hình 2. Mỗi số của tấm biển thứ nhất được thay bằng cả tấm biển thứ hai nhân với số ấy.](figs/02-vi.svg)

"Tích Kronecker đấy," giáo sư Abel vừa nói vừa tìm chiếc ô để quên ở quầy. "Nhưng nghe đâu Kronecker không phải là người đầu tiên nghĩ ra."

## Mười hai và hai

Sau hai nhịp thì sao? Nửa trái đã qua $A$ hai lần, nửa phải đã qua $B$ hai lần. Hai bên không làm phiền nhau, nên

$$(A\otimes B)(A\otimes B)=A^2\otimes B^2$$

và cứ thế với mọi số nhịp. Kim thứ nhất về chỗ cũ sau $4,8,12,\dots$ nhịp, kim thứ hai sau $3,6,9,12,\dots$ nhịp. Lần đầu cả hai cùng về là sau mười hai nhịp, và lúc ấy tấm phiếu cũng về. Liệu tấm phiếu có thể về trước hai cây kim không? Với hai cây kim này thì không, lát nữa ta sẽ thấy vì sao. Oliver mất chiếc bánh.

![Hình 3. Chấm tô đậm nghĩa là "đã về chỗ cũ sau nhịp này".](figs/03-vi.svg)

Đến chiều cậu gỡ lại được. Cậu lắp lên trục hai cây kim giống hệt nhau, cây nào cũng quay một phần tư vòng, rồi hỏi Alice bao giờ thì cặp này về chỗ cũ. Cô đáp ngay là bốn nhịp. Ông giữ quầy thử với hai chiếc túi cũ, và viết mỗi tấm phiếu theo từng hàng:

| Số nhịp | Túi trái | Túi phải | Tấm phiếu |
|---:|---|---|---|
| 0 | $(2;\ 3)$ | $(6;\ 1)$ | $12;\ 2;\ 18;\ 3$ |
| 1 | $(-3;\ 2)$ | $(-1;\ 6)$ | $3;\ -18;\ -2;\ 12$ |
| 2 | $(-2;\ -3)$ | $(-6;\ -1)$ | $12;\ 2;\ 18;\ 3$ |

Mới hai nhịp tấm phiếu đã về chỗ cũ, trong khi mỗi cây kim mới đi được nửa vòng.

Sau hai nhịp, một phần tư vòng thành nửa vòng, và nửa vòng thì đổi dấu mọi số. Túi trái có một số $-1$, túi phải có một số $-1$, mà ở quầy này hai con số như thế bước qua gặp nhau rồi triệt tiêu. Viết bằng ký hiệu, $(-\mathbf v)\otimes(-\mathbf w)=\mathbf v\otimes\mathbf w$. Tấm phiếu về chỗ cũ trước hai chiếc túi.

Không cứ phải là số $-1$. Nếu máy trái nhân đôi mọi túi còn máy phải chia đôi mọi túi thì tấm phiếu nào cũng giữ nguyên. Hai cặp túi có chung một tấm phiếu khác phiếu 0 chỉ khác nhau ở một con số đã bước qua quầy. Vì thế máy ghép về chỗ cũ đúng khi cả ba điều sau cùng xảy ra: tấm biển trái chỉ nhân mọi túi với một con số, tấm biển phải cũng vậy, và hai con số ấy có tích bằng $1$.

Bây giờ hãy xem lại hai cây kim $4$ nhịp và $3$ nhịp. Cứ hai nhịp một lần, kim trái chỉ nhân túi với một con số, lần lượt là $-1$ rồi $1$. Kim phải làm thế sau $3,6,9,12,\dots$ nhịp, và lần nào con số cũng là $1$. Vậy con số bên trái cũng phải là $1$, nghĩa là sau $4,8,12,\dots$ nhịp. Nhịp đầu tiên có mặt trong cả hai dãy là nhịp mười hai.

::: {.verse}
**Mười hai giờ**

| Kim này bốn nhịp về nhà,
| Kim kia ba nhịp đã là tới nơi.
| Mấy lần lỡ hẹn nhau rồi,
| Cơm canh nguội ngắt, chẳng ngồi được lâu.
| Nhịp mười hai, cửa mở mau,
| Hai kim về đủ, cùng nhau ngồi vào.
:::

## Ghép đôi hay chỉ là hàng xóm

Dưới đáy Xưởng Tối có Số Tám, cỗ máy tám mặt số. Mỗi nhịp, mặt số nào cũng nhận một con số mới, tính từ những con số mà các mặt số vừa chỉ. Cây kim thứ nhất của chúng ta nằm ở mặt số $5$ và $6$ của cỗ máy ấy, cây kim thứ hai nằm ở mặt số $7$ và $8$. Vậy Số Tám đã ghép hai cây kim với nhau chưa?

Chưa. Ở đó chúng là hàng xóm. Hai mặt số thuộc về kim này, hai mặt số thuộc về kim kia, và tấm biển có hai tấm biển nhỏ trên đường chéo, ở hai góc kia toàn số $0$. Cỡ của tấm biển là $2+2=4$. Tấm biển ghép có cỡ $2\cdot2=4$. Hai cỡ bằng nhau chẳng qua vì $2+2$ tình cờ bằng $2\cdot2$. Nếu hai tấm biển có cỡ $2$ và $3$ thì hàng xóm cần $5$ mặt số, còn máy ghép cần $6$.

![Hình 4. Bên trái vạch: hai tấm biển cỡ 2 và 2, khi là hàng xóm và khi ghép đôi. Bên phải vạch: hai tấm biển cỡ 2 và 3.](figs/04-vi.svg)

Sự khác nhau ấy còn thấy ở trị riêng. Vector riêng giữ nguyên đường thẳng của mình, và cỗ máy chỉ nhân vector ấy với trị riêng. Hãy lấy hai tấm biển dễ theo dõi:

$$P=\begin{pmatrix}2&1\\0&3\end{pmatrix}\qquad Q=\begin{pmatrix}1&0\\4&5\end{pmatrix}$$

$P$ có các trị riêng $2$ và $3$, với các vector $(1;\ 0)$ và $(1;\ 1)$. $Q$ có các trị riêng $1$ và $5$, với các vector $(1;\ -1)$ và $(0;\ 1)$. Là hàng xóm thì hai bên giữ nguyên bốn trị riêng $2;\ 3;\ 1;\ 5$. Còn khi ghép đôi, ta lấy một vector riêng bên trái và một vector riêng bên phải. Chẳng hạn nửa trái được nhân với $2$, nửa phải được nhân với $5$. Cả hai con số bước ra đứng trước tấm phiếu, vậy tấm phiếu được nhân với $10$.

| | $1$ | $5$ |
|---|:---:|:---:|
| $\mathbf2$ | $2$ | $10$ |
| $\mathbf3$ | $3$ | $15$ |

Vậy các trị riêng của máy ghép lại là một tấm bảng gồm mọi tích. Tổng của chúng là $30$, bằng vết của $P$ nhân với vết của $Q$, tức là $5\cdot6$. Tích của chúng là $900$. Trong tích ấy, mỗi số $2$ và $3$ có mặt hai lần, mỗi số $1$ và $5$ cũng thế, nên tích bằng $(2\cdot3)^2(1\cdot5)^2=6^2\cdot5^2$, tính được từ định thức của $P$ và của $Q$.

## Cứ để tấm biển lớn trong ngăn kéo

Với hai tấm biển cỡ $40$, tấm biển lớn có $1600$ hàng và $1600$ cột. Dùng một lần là phải làm $1600\cdot1600=2\,560\,000$ phép nhân.

Ông giữ quầy không bao giờ viết tấm biển ấy ra. Ông để tấm phiếu nguyên dạng bảng, gọi là $X$. Máy bên trái làm việc với từng cột của bảng, đó là $AX$. Máy bên phải phải làm việc với từng hàng. Nhưng một tấm biển đứng trước bảng thì làm việc với các cột. Vì thế ta lật bảng cho hàng thành cột, áp dụng $B$, rồi lật kết quả trở lại. Khi lật một tích thì hai thừa số đổi chỗ cho nhau, nên $B(AX)^{\mathsf T}$ trở thành $AXB^{\mathsf T}$, và chính $B$ cũng bị lật:

$$(A\otimes B)\ \text{đưa}\ X\ \longmapsto\ AXB^{\mathsf T}$$

Với hai cây kim và tấm bảng cũ, ta được:

$$\begin{gathered}AX=\begin{pmatrix}0&-1\\1&0\end{pmatrix}\begin{pmatrix}12&2\\18&3\end{pmatrix}=\begin{pmatrix}-18&-3\\12&2\end{pmatrix}\\[4pt]AXB^{\mathsf T}=\begin{pmatrix}-18&-3\\12&2\end{pmatrix}\begin{pmatrix}0&1\\-1&-1\end{pmatrix}=\begin{pmatrix}3&-15\\-2&10\end{pmatrix}\end{gathered}$$

Đó đúng là tấm bảng mới ở trên. Với cỡ $40$, đây là hai phép nhân ma trận bình thường, mỗi phép tốn $40\cdot40\cdot40=64\,000$ phép nhân, tổng cộng $128\,000$. Kết quả như nhau mà công việc chỉ còn một phần hai mươi.

![Hình 5. Công việc cho một lần dùng máy ghép. Mỗi viên gạch là 128 000 phép nhân.](figs/05-vi.svg)

Nhiều cuốn sách xếp chồng các cột của $X$ thay vì các hàng, và khi đó hai thừa số đứng theo thứ tự ngược lại. Đọc sách nào thì phải xem sách ấy xếp theo kiểu nào.

Nhờ thế ta cũng giải được một phương trình mà ẩn là cả một tấm bảng $X$, một lần đứng bên phải một tấm biển, một lần đứng bên trái một tấm biển khác:

$$\begin{pmatrix}1&1\\0&2\end{pmatrix}X+X\begin{pmatrix}1&0\\0&2\end{pmatrix}=\begin{pmatrix}3&4\\3&4\end{pmatrix}$$

Vế trái là một cỗ máy tuyến tính nhận các tấm bảng, vậy đây là bốn phương trình bình thường cho bốn ô của $X$. Mỗi tấm biển có các trị riêng $1$ và $2$. Ta thử tấm bảng chỉ có một số $1$, ở góc trên bên phải. Tấm biển thứ nhất trả lại một lần bảng ấy, tấm biển thứ hai trả lại hai lần, rồi hai kết quả được cộng lại:

$$\begin{pmatrix}0&1\\0&0\end{pmatrix}\ \longmapsto\ \begin{pmatrix}0&1\\0&0\end{pmatrix}+\begin{pmatrix}0&2\\0&0\end{pmatrix}=(1+2)\begin{pmatrix}0&1\\0&0\end{pmatrix}$$

Vậy mỗi trị riêng của cỗ máy này là tổng của một trị riêng của tấm biển thứ nhất và một trị riêng của tấm biển thứ hai: $1+1$, $1+2$, $2+1$ và $2+2$. Không tổng nào bằng $0$, nên vế phải là gì thì cũng có đúng một $X$. Ở đây $X$ là bảng gồm bốn số $1$. Nếu tấm biển thứ hai có trị riêng $-1$ thay cho $1$ thì sẽ có tổng $1+(-1)=0$, và cỗ máy nuốt mất một tấm bảng khác $0$ nào đó. Khi ấy, tùy vế phải, phương trình sẽ vô nghiệm hoặc có nhiều nghiệm.

## Con đường đã đi

![Hình 6. Con đường của truyện này.](figs/06-vi.svg)

Sau đống giấy gói còn một gói thứ ba, dài và hẹp, bên trong có một chiếc đồng hồ đo và một mũi tên. Đồng hồ đo thì nhận một cú đẩy rồi chỉ một con số, còn mũi tên thì chính là một cú đẩy. Ông giữ quầy nhìn hết khay này đến khay kia. Đồng hồ đo có ghép được với mũi tên không nhỉ?

## Bí mật toán học

> Cho $S:V\to V'$ và $T:W\to W'$ là hai ánh xạ tuyến tính trên trường $F$.
>
> **Tích tensor của hai ánh xạ:** có đúng một ánh xạ tuyến tính $S\otimes T:V\otimes W\to V'\otimes W'$ thỏa mãn $(S\otimes T)(\mathbf v\otimes\mathbf w)=S\mathbf v\otimes T\mathbf w$.
>
> **Tích Kronecker:** nếu $S$ và $T$ có ma trận $A$ và $B$ thì ma trận của $S\otimes T$ gồm các khối $a_{ij}B$. Cơ sở được đọc theo thứ tự $\mathbf e_1\otimes\mathbf f_1,\mathbf e_1\otimes\mathbf f_2,\dots,\mathbf e_2\otimes\mathbf f_1,\dots$
>
> **Quy tắc:** $(A\otimes B)(C\otimes D)=AC\otimes BD$ nếu các cỡ khớp nhau, $(A\otimes B)^{-1}=A^{-1}\otimes B^{-1}$ nếu cả hai ma trận đều khả nghịch, và $(A\otimes B)^{\mathsf T}=A^{\mathsf T}\otimes B^{\mathsf T}$.
>
> **Vết, định thức, trị riêng**, với $A$ cỡ $n$ và $B$ cỡ $m$: $\operatorname{tr}(A\otimes B)=\operatorname{tr}A\cdot\operatorname{tr}B$ và $\det(A\otimes B)=(\det A)^m(\det B)^n$. Trên $\mathbb C$, tính cả bội, các trị riêng của $A\otimes B$ là các tích $\lambda_i\mu_k$, còn các trị riêng của $A\otimes I+I\otimes B$ là các tổng $\lambda_i+\mu_k$.
>
> **Về chỗ cũ:** cho $V$ và $W$ khác $\{\mathbf 0\}$, và $V'=V$, $W'=W$. Ánh xạ $S\otimes T$ là ánh xạ đồng nhất khi và chỉ khi $S=c\,I$ và $T=c^{-1}I$ với một số $c\ne0$.
>
> **Trên các bảng:** $A\otimes B$ đưa $X\mapsto AXB^{\mathsf T}$. Trên $\mathbb C$, phương trình $AX+XB=G$ có đúng một nghiệm $X$ với mỗi vế phải $G$ khi và chỉ khi không tổng $\lambda_i+\mu_k$ nào bằng $0$.

Cách đọc các ký hiệu: bây giờ $\otimes$ đứng giữa hai cỗ máy. $I$ là tấm biển của cỗ máy không thay đổi gì. $\operatorname{tr}$ là vết, tức là tổng các số trên đường chéo chính. Lập luận về trị riêng trong truyện cần có đủ vector riêng. Trong trường hợp chung, trước hết người ta đưa cả hai tấm biển về dạng tam giác, như ở Chương 5. $B\otimes A$ là một tấm biển khác với $A\otimes B$, gồm cùng những con số ấy nhưng ở chỗ khác.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| $A\otimes B$ | Hai cây kim chung một trục | Mỗi bên lo một nửa |
| Tích Kronecker | Trong mỗi số của tấm biển này là cả tấm biển kia | Viết ra cỗ máy ghép |
| $(A\otimes B)^k=A^k\otimes B^k$ | Bữa cơm lúc mười hai nhịp | Đếm nhịp cho từng nửa |
| Cùng về chỗ cũ | Hai kim quay một phần tư vòng, về sau 2 nhịp | Hai bên chỉ nhân với $c$ và $1/c$ |
| Hàng xóm | Số Tám, mặt số 5 đến 8 | Phân biệt $m+n$ với $mn$ |
| $AXB^{\mathsf T}$ | Tấm biển nằm trong ngăn kéo | Bớt phần lớn công việc |

## Thử nghĩ xem

1. Viết tấm biển $\begin{pmatrix}1&2\end{pmatrix}\otimes\begin{pmatrix}3\\4\end{pmatrix}$.
2. Với các tấm biển cỡ $2$ của truyện này, $I\otimes B$ trông như thế nào?
3. Một cây kim về chỗ cũ sau $4$ nhịp, một cây kim khác sau $6$ nhịp. Trước lúc ấy, không có nhịp nào mà tác dụng của kim chỉ là nhân mọi túi với cùng một con số. Máy ghép về chỗ cũ sau bao nhiêu nhịp?

::: {.answers}
**Lời giải.** 1. Ở chỗ của $1$ và $2$ ta đặt cột $(3;\ 4)$ và cột gấp đôi của cột ấy, vậy tấm biển là $\begin{pmatrix}3&6\\4&8\end{pmatrix}$. 2. $B$ nằm hai lần trên đường chéo, hai góc kia toàn số $0$. Cỗ máy này xoay mỗi hàng của tấm phiếu bằng $B$. 3. Ở cùng một nhịp, cả hai kim đều phải chỉ nhân túi với một con số, mà ở đây điều đó nghĩa là cả hai cùng về chỗ cũ. Vậy là sau $12$ nhịp, bội chung nhỏ nhất của $4$ và $6$. Sau $24$ nhịp thì cả hai về lần thứ hai.
:::

## Ghi chú lịch sử

**Một tích mang nhầm tên.** Johann Georg Zehfuss đang dạy ở Heidelberg khi công bố bài báo ngắn "Về một loại định thức" vào năm 1858. Trong bài có quy tắc $\det(A\otimes B)=(\det A)^m(\det B)^n$. Bài báo bị bỏ quên hơn năm mươi năm, đến khi Thomas Muir tìm lại được và gọi đó là "định thức Zehfuss". Lúc ấy các sách giáo khoa đã bắt đầu gắn tích này với Leopold Kronecker, và cái tên ấy còn lại đến nay. Hai chuyên gia về ma trận là Horn và Johnson viết rằng chưa thấy bằng chứng nào cho thấy Kronecker là người đi trước.

*Nguồn: "Johann Georg Zehfuss", MacTutor, Đại học St Andrews, trích lời Horn và Johnson, cùng Henderson, Pukelsheim và Searle.*
