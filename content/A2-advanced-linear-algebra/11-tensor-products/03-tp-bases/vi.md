---
title: Cặp nào làm ra tấm bảng này?
form: 2
quote: "Nhặt được một chiếc găng tay. Đeo tay nào cũng lọt, mà tay nào cũng chật."
by: "Tờ giấy dán ở cửa sổ phòng vé tàu điện"
---

Phiếu nhặt được thì cấm vứt. Đâu đó trong Xưởng có những bu lông và đai ốc đã được giới thiệu với nhau, giờ đang chờ mãi không thấy ai gọi. Vì thế sáng hôm sau trên quầy có thông báo: NHẶT ĐƯỢC MỘT TẤM PHIẾU. AI LÀ CHỦ, XIN TẢ HAI CHIẾC TÚI. Còn chính tấm phiếu thì ông giữ quầy úp dưới bàn tay, không cho ai nhìn.

$$\begin{pmatrix}2&4\\3&6\end{pmatrix}$$

Đến trưa có bốn lá thư gửi về, của bốn người chưa từng gặp nhau.

| Thư | Túi trái | Túi phải | Phiếu của cặp này |
|---:|---|---|---|
| 1 | $(2;\ 3)$ | $(1;\ 2)$ | $2;\ 4$ trên $3;\ 6$ |
| 2 | $(4;\ 6)$ | $(\tfrac12;\ 1)$ | $2;\ 4$ trên $3;\ 6$ |
| 3 | $(2;\ 6)$ | $(1;\ 2)$ | $2;\ 4$ trên $6;\ 12$ |
| 4 | $(-2;\ -3)$ | $(-1;\ -2)$ | $2;\ 4$ trên $3;\ 6$ |

Ba người tả đúng, và ba người tả ba cặp túi khác nhau. Ông giữ quầy đã phòng kẻ gian, nhưng chuyện này thì ông không ngờ tới.

## Nhìn các hàng là biết

Alice không ngạc nhiên. Con số được phép bước qua mặt quầy, và thư 1, 2, 4 chỉ khác nhau ở một con số đã bước sang: số $2$ ở thư 2, số $-1$ ở thư 4. Điều cô muốn biết là làm sao đi từ tấm phiếu về một cặp túi mà không phải chờ bưu điện.

Mỗi hàng của tấm phiếu là túi phải nhân với một số của túi trái. Vậy các hàng của tấm phiếu đều là bội của cùng một bộ số. Ở đây hai hàng là $(2;\ 4)$ và $(3;\ 6)$, tức là $2$ lần $(1;\ 2)$ và $3$ lần $(1;\ 2)$. Cho $(1;\ 2)$ vào túi phải, cho hai số $2$ và $3$ vào túi trái, ta được đúng lá thư 1.

![Hình 1. Túi phải ghi phía trên bảng, túi trái ghi bên cạnh. Mỗi hàng là túi phải nhân với một con số.](figs/01-vi.svg)

Không cần tìm bộ số ấy cũng nhận ra được. Lấy hai hàng và hai cột. Chúng gặp nhau ở bốn ô, và ta nhân chéo. Với tấm phiếu nhặt được, ta có $2\cdot6=12$ và $4\cdot3=12$. Nếu bảng do cặp $\mathbf v$, $\mathbf w$ làm ra thì hai tích chéo phải bằng nhau, vì cả hai cùng gồm bốn con số ấy:

$$(v_1w_1)(v_2w_2)=(v_1w_2)(v_2w_1)$$

Ta gọi đó là **phép thử chéo**. Bảng lớn thì có nhiều phép thử chéo, mỗi cách chọn hai hàng và hai cột cho một phép thử, và một tấm phiếu phải qua được tất cả.

Còn chiều ngược lại? Một bảng qua được mọi phép thử chéo có phải là tấm phiếu không? Nếu các ô đều là $0$ thì hai túi rỗng là đủ. Nếu không, có một ô khác $0$. Chẳng hạn đó là số $2$ ở góc tấm phiếu nhặt được. Hàng của ô ấy là $(2;\ 4)$, số bên phải gấp $2$ lần số bên trái. Phép thử chéo nói $2\cdot6=4\cdot3$. Chia cho $2$ thì được $6=2\cdot3$, vậy ở hàng dưới số bên phải cũng gấp $2$ lần số bên trái. Với bảng lớn hơn, phép tính ấy cứ lặp lại cho từng hàng, từng cột. Mọi hàng đều là bội của hàng ban đầu, và như thế là một tấm phiếu.

## Tấm phiếu không cặp nào làm ra

Buổi chiều có người nộp tấm phiếu nhặt được thứ hai, tìm thấy dưới gầm bàn cân.

$$\begin{pmatrix}1&0\\0&1\end{pmatrix}$$

Lần này ông giữ quầy không viết thông báo. Phép thử chéo cho $1\cdot1=1$ và $0\cdot0=0$. Vậy trên đời không có cặp túi nào ứng với tấm phiếu này, dù ai nhận mình là chủ đi nữa. Nó là tổng của hai tấm phiếu, như ta đã thấy ở truyện 11.1: một bu lông sắt với một đai ốc tròn, và một bu lông đồng với một đai ốc vuông.

Nhưng có chắc là hai cặp ấy không? Oliver thử vài cách trên giấy kẻ ô, dùng cả nửa con bu lông lẫn bu lông còn nợ, và tìm ra hai cặp khác:

$$\tfrac12\begin{pmatrix}1&1\\1&1\end{pmatrix}+\tfrac12\begin{pmatrix}1&-1\\-1&1\end{pmatrix}=\begin{pmatrix}1&0\\0&1\end{pmatrix}$$

Bảng thứ nhất là phiếu của $(1;\ 1)$ với $(1;\ 1)$, bảng thứ hai là phiếu của $(1;\ -1)$ với $(1;\ -1)$. Vậy ở đây không thể nói những cặp nào đã được cộng lại, dù có bỏ qua chuyện con số bước qua quầy. Chỉ có số cặp cần dùng là chắc chắn: một cặp thì thiếu, hai cặp thì đủ.

![Hình 2. Hai tổng cho cùng một kết quả. Tấm bảng không nhớ mình được cộng từ những cặp nào.](figs/02-vi.svg)

## Sáu ô vuông

Có bao nhiêu chỗ cho các tấm bảng? Giả sử túi trái có hai loại bu lông, túi phải có ba loại đai ốc. Oliver đặt hai bộ số cạnh nhau và đếm được $2+3=5$ số. Nhưng bảng của ông giữ quầy có hai hàng ba cột, và trong một ngày, khi các tấm phiếu cộng dồn lại, sáu ô ấy có thể mang sáu con số bất kỳ.

Có sáu tấm phiếu đến từ đúng một con bu lông và đúng một chiếc đai ốc. Mỗi tấm có số $1$ ở một ô và số $0$ ở các ô khác. Tấm bảng nào cũng là tổng của sáu tấm ấy với các hệ số đứng trước, và hệ số chính là những con số trong ô. Vậy sáu tấm phiếu ấy là một cơ sở, và không gian các bảng có số chiều $2\cdot3=6$.

![Hình 3. Phía trên, hai túi đặt cạnh nhau: năm con số. Phía dưới, sáu tấm phiếu của từng món lẻ: một cơ sở gồm sáu phần tử.](figs/03-vi.svg)

Nếu trong túi không phải là bộ số thì mọi chuyện vẫn thế. Gọi $\mathbf e_1,\mathbf e_2$ là một cơ sở bên trái và $\mathbf f_1,\mathbf f_2,\mathbf f_3$ là một cơ sở bên phải. Theo nội quy của quầy, mỗi cặp tách được thành sáu tấm phiếu $\mathbf e_i\otimes\mathbf f_j$. Và không bỏ được tấm nào trong sáu tấm. Hãy lấy quy tắc nhân tọa độ thứ $2$ của túi trái với tọa độ thứ $3$ của túi phải. Quy tắc này song tuyến tính, nên theo lời hứa trên tường, đó là một quy tắc tuyến tính trên các bảng, với kết quả là một con số. Ở Xưởng, quy tắc như thế gọi là đồng hồ đo, và chiếc đồng hồ đo này chỉ đo một ô. Với $\mathbf e_2\otimes\mathbf f_3$, kim chỉ $1$. Với năm tấm kia, kim chỉ $0$. Nếu $\mathbf e_2\otimes\mathbf f_3$ là tổ hợp của năm tấm kia thì kim cũng phải chỉ $0$. Nói chung, số chiều $m$ và số chiều $n$ cho ra số chiều $mn$.

Kệ hàng dài vô tận cũng làm được như thế. Cho túi trái đựng một đa thức của $x$, túi phải đựng một đa thức của $y$. Các cặp $x^a\otimes y^b$ là một cơ sở, mỗi cặp một ô trong tấm bảng không có mép cuối. Mỗi đơn hàng chỉ điền vào hữu hạn ô, và đơn hàng $2\,x\otimes y^3+x^2\otimes1$ chẳng qua là đa thức $2xy^3+x^2$ của hai chữ.

::: {.verse}
**Phiếu rơi**

| Nhặt lên một mảnh giấy rơi,
| Mặt sau chẳng có tên người nào ghi.
| Ba người viết đến tức thì,
| Túi ai cũng khác, chẳng gì giống nhau.
| Ba người cùng đúng từng câu,
| Phiếu kia biết trả về đâu bây giờ?
:::

## Gỡ từng cặp một

Ông giữ quầy cộng phiếu mỗi ngày vào một tờ. Ông là người ngăn nắp, và ông thích biết ít nhất bao nhiêu cặp túi thì làm ra được tờ ấy. Tờ của ngày hôm qua có hai hàng ba cột:

$$\begin{pmatrix}2&4&6\\1&5&3\end{pmatrix}$$

Đây không phải là một tấm phiếu, vì $2\cdot5=10$ còn $4\cdot1=4$. Nhưng có thể đây là một tấm phiếu cộng với phần còn lại. Bắt đầu từ một ô khác $0$, ở đây là số $2$ trong góc. Hàng của ô ấy chia cho $2$ được $(1;\ 2;\ 3)$, ta cho vào túi phải. Cột của ô ấy là $(2;\ 1)$, ta cho vào túi trái. Phiếu của cặp này có hàng đầu và cột đầu giống hệt tờ cộng. Gỡ tấm phiếu này ra:

$$\begin{pmatrix}2&4&6\\1&5&3\end{pmatrix}-\begin{pmatrix}2&4&6\\1&2&3\end{pmatrix}=\begin{pmatrix}0&0&0\\0&3&0\end{pmatrix}$$

Phần còn lại là phiếu của $(0;\ 1)$ với $(0;\ 3;\ 0)$. Vậy hai cặp là đủ, còn một cặp thì không.

![Hình 4. Tờ cộng của một ngày, tách thành hai tấm phiếu.](figs/04-vi.svg)

Số cặp ít nhất gọi là **hạng của tensor**. Nếu một bảng là tổng của $r$ tấm phiếu thì mỗi hàng của bảng là tổ hợp của $r$ chiếc túi phải. Vậy các hàng sinh ra một không gian có số chiều không quá $r$. Ngược lại, nếu các hàng sinh ra một không gian có số chiều $r$, ta chọn $r$ bộ số làm cơ sở cho không gian ấy. Mỗi hàng là tổ hợp của các bộ số này, và như thế nghĩa là bảng bằng tổng của $r$ tấm phiếu. Số cặp ít nhất chính là hạng của bảng, đúng là cái hạng ta vẫn nói khi xét các tấm biển.

Điều này cũng cho ta biết thêm về hạng. Cụm từ "số cặp ít nhất" không nhắc gì đến tọa độ. Ai đó chọn cơ sở khác cho bên trái hay bên phải thì các số trong bảng thay đổi, nhưng hạng vẫn thế.

## Khay thứ ba

Thứ Sáu hằng tuần, trên quầy có thêm khay thứ ba: bu lông, đai ốc và vòng đệm. Thứ tự các khay không quan trọng lắm. Đổi chỗ trái với phải thì bảng được lật, hàng thành cột. Bu lông gặp đai ốc trước hay gặp vòng đệm trước cũng không sao. Khay có hai ngăn thì cho hai bảng đặt cạnh nhau. Nhưng có ba khay thì chính tấm bảng biến thành một cái hộp, các con số xếp thành từng lớp.

Giả sử có hai loại bu lông, hai loại đai ốc và hai loại vòng đệm. Như vậy có $2\cdot2\cdot2=8$ chỗ. Ta xét cái hộp có số $1$ ở ba chỗ: bu lông $2$ với đai ốc $1$ và vòng đệm $1$; bu lông $1$ với đai ốc $2$ và vòng đệm $1$; bu lông $1$ với đai ốc $1$ và vòng đệm $2$. Nói cách khác, số $1$ nằm ở những chỗ có đúng một khay góp món loại $2$, còn năm chỗ kia là số $0$.

![Hình 5. Bên trái là cái hộp có ba số 1. Lớp đằng trước là của bu lông 1, lớp đằng sau là của bu lông 2. Bên phải là cái hộp làm từ hai bộ ba, sẽ giải thích ngay sau đây.](figs/05-vi.svg)

Cái hộp bên trái là tổng của ba bộ ba, mỗi số $1$ một bộ. Hai bộ thì không đủ. Điều đó ta thừa nhận, không chứng minh; lời chứng minh có trong các sách về tensor. Nhưng hãy xem ông giữ quầy làm được gì với hai bộ. Ông lấy bộ ba mà cả ba túi đều là $(1;\ \tfrac1{10})$, trừ đi bộ ba mà cả ba túi đều là $(1;\ 0)$, rồi nhân tất cả với $10$. Ở bộ ba thứ nhất, chỗ của bu lông $1$, đai ốc $2$ và vòng đệm $1$ mang số $1\cdot\tfrac1{10}\cdot1$, và cứ thêm một món loại $2$ là thêm một thừa số $\tfrac1{10}$. Bộ ba kia chỉ có một số $1$, ở chỗ của bu lông $1$, đai ốc $1$ và vòng đệm $1$. Kết quả là:

| Số khay góp món loại 2 | Số chỗ | Cần có | Đang có |
|---|:---:|:---:|:---:|
| Không khay nào | 1 | $0$ | $10\cdot(1-1)=0$ |
| Một khay | 3 | $1$ | $10\cdot\tfrac1{10}=1$ |
| Hai khay | 3 | $0$ | $10\cdot\tfrac1{100}=\tfrac1{10}$ |
| Ba khay | 1 | $0$ | $10\cdot\tfrac1{1000}=\tfrac1{100}$ |

Thay $\tfrac1{10}$ bằng $\tfrac1{1000}$ và thay $10$ bằng $1000$ thì không chỗ nào sai quá $\tfrac1{1000}$. Vậy hai bộ ba có thể đến gần cái hộp bao nhiêu tùy thích, mà không bao giờ tới nơi.

Bảng phẳng không như thế. Nếu những bảng làm từ một cặp tiến mỗi lúc một gần tới một tấm bảng, thì suốt dọc đường hai tích chéo luôn bằng nhau, nên ở cuối đường chúng vẫn bằng nhau. Với những bảng làm từ $r$ cặp, ta lấy định thức của mọi mảnh vuông gồm $r+1$ hàng và $r+1$ cột. Các định thức ấy đều bằng $0$ khi và chỉ khi hạng không quá $r$. Định thức được tính từ các ô chỉ bằng phép nhân, cộng và trừ, nên ở cuối đường nó vẫn bằng $0$.

Với bảng phẳng, muốn tìm hạng ta chỉ cần khử các hàng. Với hộp thì chưa ai biết cách nào vừa nhanh vừa lúc nào cũng dùng được. Năm 1990, J. Håstad chứng minh rằng câu hỏi này là NP-khó: có cách nhanh cho nó thì cũng có cách nhanh cho nhiều bài toán nổi tiếng khác, mà chưa ai tìm được cách nhanh cho bài nào trong số ấy. Ta thừa nhận điều này, không chứng minh. Ba khay thì ông giữ quầy chỉ nhận vào thứ Sáu.

## Con đường đã đi

![Hình 6. Con đường của truyện này.](figs/06-vi.svg)

Hôm thứ Bảy, xưởng mặt số gửi xuống hai gói hàng, không kèm chiếc túi nào. Một gói đựng cây kim cứ bốn nhịp thì về chỗ cũ, gói kia đựng cây kim cứ ba nhịp thì về chỗ cũ. Giấy gửi kèm ghi: "Nhờ ghép giúp." Ông giữ quầy nhìn hai chiếc khay của mình. Phiếu của hai cỗ máy thì viết thế nào đây?

## Bí mật toán học

> Cho $\mathbf e_1,\dots,\mathbf e_m$ là một cơ sở của $V$ và $\mathbf f_1,\dots,\mathbf f_n$ là một cơ sở của $W$, trên trường $F$.
>
> **Cơ sở:** $mn$ tensor $\mathbf e_i\otimes\mathbf f_j$ là một cơ sở của $V\otimes W$. Vậy $\dim(V\otimes W)=\dim V\cdot\dim W$. Cơ sở vô hạn cũng cho một cơ sở của $V\otimes W$ theo cách ấy.
>
> **Bảng:** mỗi tensor $\sum t_{ij}\,\mathbf e_i\otimes\mathbf f_j$ là một bảng $(t_{ij})$, và $\mathbf v\otimes\mathbf w$ là bảng $\mathbf v\mathbf w^{\mathsf T}$ gồm mọi tích.
>
> **Hạng của tensor:** số ít nhất các tensor thuần có tổng bằng $t$. Với hai thừa số, đó là hạng của bảng, trong hai cơ sở bất kỳ.
>
> **Phép thử chéo:** tensor $t\ne0$ là thuần khi và chỉ khi $t_{ij}t_{kl}=t_{il}t_{kj}$ với mọi hàng $i,k$ và mọi cột $j,l$.
>
> **Các đẳng cấu tự nhiên:** $V\otimes W\cong W\otimes V$, $(U\otimes V)\otimes W\cong U\otimes(V\otimes W)$ và $(V_1\oplus V_2)\otimes W\cong(V_1\otimes W)\oplus(V_2\otimes W)$.

Cách đọc các ký hiệu: $\cong$ nghĩa là có một đẳng cấu khớp hai không gian với nhau, ở đây là đẳng cấu đưa mỗi cặp tới chính cặp ấy, chỉ khác thứ tự hoặc cách nhóm. Trong $\mathbf v\mathbf w^{\mathsf T}$, cột đứng bên trái và hàng đứng bên phải, nên tích là một bảng, không phải một số. Với tấm phiếu nhặt được, phép thử chéo $t_{11}t_{22}=t_{12}t_{21}$ là $2\cdot6=4\cdot3$. Dấu $\oplus$ là chiếc khay có hai ngăn.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Các hàng của tấm phiếu | Đều là bội của một bộ số | Tìm ra một cặp |
| Phép thử chéo | Hai hàng, hai cột, nhân chéo | Biết ngay là không có cặp nào |
| Cơ sở | Một ô mang số $1$ | Số chiều $mn$, không phải $m+n$ |
| Hạng của tensor | Gỡ từng cặp một | Số cặp ít nhất |
| Không cần cơ sở | "Số cặp ít nhất" | Hạng không đổi trong mọi tọa độ |
| Ba khay | Cái hộp ngày thứ Sáu | Biết phần dễ dừng ở đâu |

## Thử nghĩ xem

1. Tìm một cặp túi cho bảng có các hàng $(3;\ 1)$, $(6;\ 2)$ và $(12;\ 4)$.
2. Bảng có hai hàng $(1;\ 1)$ và $(1;\ 2)$ có phải là một tấm phiếu không? Nếu không, hãy viết thành tổng của hai tấm.
3. Ba khay lần lượt có chỗ cho $2$, $3$ và $4$ loại đồ. Không gian các hộp có số chiều bao nhiêu?

::: {.answers}
**Lời giải.** 1. Mọi hàng đều là bội của $(3;\ 1)$, với các hệ số $1;\ 2;\ 4$. Vậy $(1;\ 2;\ 4)$ với $(3;\ 1)$ là một cặp. 2. Không, vì $1\cdot2=2$ còn $1\cdot1=1$. Một cách viết là $(1;\ 1)\otimes(1;\ 1)+(0;\ 1)\otimes(0;\ 1)$. Còn nhiều cách khác. 3. Mỗi cách chọn ba món cho một hộp cơ sở, vậy có $2\cdot3\cdot4=24$.
:::

## Ghi chú lịch sử

**Năm số và chín số.** Gibbs gọi hai vector viết cạnh nhau là một "dyad", và gọi tổng của các dyad là một "dyadic". Trong tập bài giảng in cho sinh viên, ông so sánh hai thứ ấy cho các vector trong không gian. Ông viết rằng một dyad cần năm số độc lập, còn một dyadic cần chín. Phép thử chéo giải thích được cả hai con số. Hai túi, mỗi túi ba số, là sáu số, và mất đi một vì một thừa số có thể bước qua mặt quầy. Bảng ba hàng ba cột thì có chín ô.

*Nguồn: J. W. Gibbs, "Elements of Vector Analysis", các mục 107 và 114, trong The Scientific Papers of J. Willard Gibbs, tập 2, 1906.*

**Câu hỏi của ông giữ quầy làm nhan đề.** Năm 1927, Frank L. Hitchcock công bố một bài báo có nhan đề dịch ra là "Biểu diễn một tensor hay một polyadic thành tổng các tích". "Polyadic" chính là thứ nằm trên quầy vào ngày thứ Sáu, khi có từ ba khay trở lên. Viết một tensor thành tổng các tích, rồi hỏi cần bao nhiêu tích, đó là nội dung của truyện này. Bài báo đến nay vẫn được dùng: Crossref, nơi các nhà xuất bản đăng ký bài báo của mình, đếm được hơn một nghìn công trình về sau có trích dẫn.

*Nguồn: F. L. Hitchcock, Journal of Mathematics and Physics 6 (1927), 164-189, nhan đề và số trích dẫn theo Crossref.*
