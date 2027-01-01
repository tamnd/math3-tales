---
title: To hơn đã, rồi mới tắt
form: 2
quote: "Tôi đã định nghe đến hết, nếu đoạn giữa không ồn đến thế."
by: "Một quý ông, nói vọng lên từ cầu thang"
---

Tiếng vọng vốn lịch sự. Người ta nói gì thì nhắc lại đúng như vậy, nhắc xong mới bắt đầu quên. Xưởng Tối, nằm sâu dưới Thung lũng Cỗ Máy, có một căn phòng mà tiếng vọng quên rất chậm. Cô bé Alice, chưa hiểu vì sao thì chưa chịu về, đã xin một cái ghế để ngồi nghe.

Ngồi cạnh Alice là Oliver. Cậu không thích làm người thứ hai, kể cả lúc ra về, nên chọn cái ghế gần cửa nhất. Giáo sư Abel thì đứng. Bà Dunmirra, đốc công của xưởng, nhắm mắt lại như mọi lần nghe máy, rồi gõ một cái.

## Căn phòng trả lời chính mình

Trên tường treo một tấm biển đồng, tức là một ma trận. Tấm biển nhận một cú đẩy, là một cặp số dành cho hai mặt số, rồi trả lại một cú đẩy khác. Mỗi lần như thế là một nhịp. Ở các phòng khác, câu trả lời đi ra bằng cửa. Ở phòng này, câu trả lời bay tới bức tường cuối phòng, bật về, rồi lại đi vào tấm biển. Vậy sau $k$ nhịp ta có $A^k\mathbf x$, lũy thừa bậc $k$ của tấm biển tác động lên cú đẩy đầu tiên.

$$A=\begin{pmatrix}\frac12&8\\0&\frac12\end{pmatrix},\qquad A\begin{pmatrix}x\\y\end{pmatrix}=\begin{pmatrix}\frac12x+8y\\\frac12y\end{pmatrix}$$

![Hình 1. Đường đi của một cú đẩy trong phòng: vào tấm biển, tới bức tường, rồi lại vào tấm biển.](figs/01-vi.svg)

Có thể ồn đến mức nào? Ta đo cú đẩy bằng số lớn hơn trong hai số, bỏ dấu trừ. Khi ấy câu trả lời lớn nhất cho một cú đẩy cỡ $1$ chính là tổng hàng lớn nhất, ở đây là $\frac12+8=8{,}5$. Số này là chuẩn $\lVert A\rVert$ của tấm biển, và nó hứa rằng một nhịp không bao giờ làm cú đẩy lớn lên quá $8{,}5$ lần.

Bà Dunmirra chỉ đẩy mặt số thứ hai, đẩy đúng $1$. Căn phòng trả lời như sau:

| Nhịp | Mặt số thứ nhất | Mặt số thứ hai |
|---:|---:|---:|
| 0 | 0 | 1 |
| 1 | 8 | 1/2 |
| 2 | 8 | 1/4 |
| 3 | 6 | 1/8 |
| 4 | 4 | 1/16 |
| 5 | 2,5 | 1/32 |
| 6 | 1,5 | 1/64 |

Oliver kết luận rất nhanh. Một nhịp mà từ $1$ lên $8$, thế thì nhịp sau là $64$, nhịp sau nữa là $512$, trong khi mái phòng đã cũ. Đến nhịp thứ hai, to y như nhịp thứ nhất, cậu bỏ ra ngoài. Cậu không nghe được nhịp thứ ba, cũng chẳng nghe được nhịp thứ tư. Khi căn phòng đã im hẳn, mọi người phải ra cầu thang tìm cậu về. Cậu đang ngồi giữ chặt cái mũ mà Alice vừa trả lại.

## Mỗi hành trình có một bước nhảy

Vì sao lúc đầu to lên, và vì sao cuối cùng lại tắt? Hãy đọc hai hàng của tấm biển. Sau mỗi nhịp, mặt số nào cũng giữ lại một nửa con số vừa chỉ. Cũng trong nhịp ấy, mặt số thứ nhất được thêm một phần nữa: tám lần con số mà mặt số thứ hai vừa chỉ.

Vậy mỗi phần nằm trên mặt số thứ nhất đều đã đi một hành trình. Thoạt đầu nó ở mặt số thứ hai vài nhịp, mỗi nhịp mất một nửa. Rồi nó nhảy sang và lớn gấp tám. Sau đó nó ở lại mặt số thứ nhất và tiếp tục mất một nửa mỗi nhịp. Trong một hành trình $k$ nhịp có đúng một bước nhảy và $k-1$ lần chia đôi. Bước nhảy có thể rơi vào nhịp thứ nhất, nhịp thứ hai hay bất cứ nhịp nào sau đó, nên có $k$ hành trình như thế. Mặt số thứ nhất cộng tất cả lại:

$$k\cdot 8\cdot\left(\tfrac12\right)^{k-1}$$

![Hình 2. Ba hành trình của ba nhịp. Hành trình nào cũng có một bước nhảy, nhân với 8, và hai lần chia đôi. Cộng lại được 6.](figs/02-vi.svg)

Với $k=3$ ta được $3\cdot8\cdot\frac14=6$, đúng như trong bảng. Trong công thức này có hai sức kéo ngược nhau. Số hành trình $k$ thì tăng, nhưng tăng chậm. Phép chia đôi thì làm nhỏ đi, và nhịp nào cũng làm. Lúc đầu số $8$ thắng. Nhưng từ $10$ nhịp lên $20$ nhịp, số hành trình chỉ tăng gấp đôi, còn mỗi hành trình lại nhỏ đi $1024$ lần. Sau mười nhịp, mặt số thứ nhất chỉ $0{,}156$, sau hai mươi nhịp chỉ còn $0{,}0003$.

![Hình 3. Mặt số thứ nhất trong mười hai nhịp. Nó vọt lên ngay, đứng yên một nhịp, rồi hạ dần về 0.](figs/03-vi.svg)

## Con số quyết định đoạn cuối

Về cuối, số $\frac12$ quyết định tất cả, và muốn tìm ra số ấy thì không cần đến hành trình nào. Cú đẩy $(1;0)$ quay về thành $(\frac12;0)$, tức là chỉ nhỏ đi một nửa. Một cú đẩy khác vector 0 mà khi quay về vẫn là chính nó nhân với một số thì gọi là **vector riêng**, và số đem nhân ấy là **trị riêng**. Sau $k$ nhịp, ta đã nhân với nó $k$ lần. Trị riêng $\lambda$ có cỡ dưới $1$ thì cú đẩy của nó tắt dần, có cỡ trên $1$ thì cú đẩy ấy lớn mãi.

Một tấm biển có thể có nhiều trị riêng. Lấy cỡ của từng trị riêng rồi chọn số lớn nhất, ta được **bán kính phổ** của tấm biển, viết là $\rho(A)$, đọc là "rô của A". Dưới đường chéo chính của tấm biển này chỉ có số $0$, nên các trị riêng là những số nằm trên đường chéo chính. Ở đây $\rho(A)=\frac12$.

Phải tính cả các trị riêng phức. Tấm biển có hai hàng $0$, $-1$ và $1$, $0$ quay mọi cú đẩy đi một góc vuông, nên không cú đẩy nào quay về mà vẫn là chính nó nhân với một số. Vậy mà cú đẩy nào cũng giữ nguyên độ dài, và tiếng ồn không bao giờ tắt. Tấm biển này không có trị riêng thực nào để báo cho ta điều ấy. Nó có hai trị riêng phức $i$ và $-i$, vì hai nhịp gộp lại là nhân với $-1$. Cỡ của số phức $a+bi$ là $\sqrt{a^2+b^2}$, trong sách gọi là **môđun**, và ở đây bằng $1$.

Thế là có hai con số cùng nói về một tấm biển. Chuẩn $8{,}5$ nói về một nhịp, bán kính phổ $\frac12$ nói về đường dài. Hai số ấy khớp với nhau. Vector riêng ứng với một trị riêng thực là một cú đẩy, nó lớn lên $\lvert\lambda\rvert$ lần, mà không cú đẩy nào lớn lên quá $\lVert A\rVert$ lần. Còn vector riêng ứng với một trị riêng phức thì gồm những số phức, không phải là cú đẩy trên hai mặt số. Với nó cần thêm một bước, bạn sẽ thấy ở dưới khung cuối truyện. Do đó

$$\rho(A)\le\lVert A\rVert$$

với mọi cây thước đo cú đẩy. Có điều bản thân $\rho$ không phải là một chuẩn. Tấm biển có hai hàng $0$, $8$ và $0$, $0$ chỉ có trị riêng $0$, nên $\rho=0$, vậy mà vẫn biến cú đẩy $(0;1)$ thành $(8;0)$.

## Đổi tiền

Nhưng vì sao tiếng ồn nhất định phải tắt? Mới biết một vector riêng bị chia đôi, còn mọi cú đẩy khác thì chưa biết gì. Giáo sư Abel tìm thấy lý do trong ví tiền của mình. Cùng một món tiền, đếm từng đồng hay đếm theo cọc thì cũng vẫn là ngần ấy. Vậy với mặt số thứ nhất, ta hãy đếm theo cọc, mỗi cọc $64$. Mặt số chỉ $8$ thì bây giờ là một phần tám cọc. Mặt số thứ hai giữ nguyên như cũ.

Đổi đơn vị thì trong phòng chẳng có gì đổi, chỉ cách ghi là khác. Số $8$ ở góc thành $\frac8{64}=\frac18$, nên tấm biển bây giờ có hai hàng $\frac12$, $\frac18$ và $0$, $\frac12$. Hai tổng hàng là $\frac58$ và $\frac12$. Vậy nếu đo bằng số lớn nhất theo đơn vị mới thì sau mỗi nhịp, cú đẩy nào cũng chỉ còn nhiều nhất $\frac58$, kể cả ở nhịp đầu tiên. Sau $k$ nhịp còn nhiều nhất $(\frac58)^k$, và số này tiến về $0$.

Còn theo đơn vị cũ? Con số cũ nhiều nhất bằng $64$ lần con số mới, lúc nào cũng vẫn là $64$ ấy, mà $64\cdot(\frac58)^k$ cũng tiến về $0$. Vậy mấy nhịp đầu ồn lên bao nhiêu là tùy cây thước, còn đoạn im lặng ở cuối thì không.

Cọc càng lớn thì số ở góc càng nhỏ, nhỏ bao nhiêu tùy ý, và chuẩn của tấm biển càng sát $\frac12$. Cách này dùng được cho mọi tấm biển. Trên các số phức, nếu chọn tọa độ khéo thì tấm biển nào cũng viết được sao cho dưới đường chéo chính chỉ có số $0$ (truyện 9.1 làm việc đó). Khi ấy các trị riêng nằm trên đường chéo chính, còn những số khác có thể làm nhỏ đi bằng cách chọn đơn vị. Vậy luôn có một cây thước cho chuẩn sát $\rho(A)$ đến mức nào cũng được. Từ đó ta có định lý của căn phòng:

$$A^k\to0\quad\text{khi và chỉ khi}\quad\rho(A)<1$$

Nếu $\rho(A)$ từ $1$ trở lên thì vector riêng ứng với trị riêng ấy không bao giờ tắt, nên các lũy thừa không thể tiến về $0$.

## Căn của các chuẩn nói gì

Dùng cây thước cũ cũng nghe ra được $\rho$. Chuẩn của cả $k$ nhịp gộp lại là $\lVert A^k\rVert$. Hãy hỏi: nếu nhịp nào cũng nhân với cùng một số, thì phải nhân với số nào để sau $k$ nhịp được đúng như vậy? Đó là căn bậc $k$. Với hai nhịp, chuẩn là $8{,}25$, và $\sqrt{8{,}25}\approx2{,}87$.

| Số nhịp $k$ | $\lVert A^k\rVert$ | Căn bậc $k$, khoảng |
|---:|---:|---:|
| 1 | 8,5 | 8,5 |
| 2 | 8,25 | 2,87 |
| 5 | 2,53 | 1,20 |
| 10 | 0,157 | 0,83 |
| 20 | 0,0003 | 0,67 |
| 100 | dưới $10^{-26}$ | 0,54 |

![Hình 4. Hệ số của mỗi nhịp, tính từ 1 đến 40 nhịp. Hệ số này hạ dần xuống bán kính phổ một phần hai và không bao giờ xuống thấp hơn.](figs/04-vi.svg)

Hệ số của mỗi nhịp hạ dần về $\frac12$. Với mọi tấm biển và mọi chuẩn, hệ số ấy luôn tiến về $\rho(A)$. Đó là **công thức Gelfand**. Lý do vẫn là chuyện đổi thước: hai cây thước chỉ hơn kém nhau nhiều nhất một số lần $C$ cố định, mà căn bậc $k$ của một số cố định thì tiến về $1$. Có khi phải đợi lâu: sau mười nhịp, hệ số của mỗi nhịp vẫn còn $0{,}83$.

Không phải tấm biển nào cũng có đoạn ồn lên ấy. Nếu tấm biển là ma trận chuẩn tắc, chẳng hạn mọi ma trận đối xứng, thì các vector riêng vuông góc với nhau (truyện 9.3). Khi đó, đo bằng độ dài, ta có $\lVert A^k\rVert_2=\rho(A)^k$ ngay từ nhịp đầu, và chẳng ai phải chạy ra cầu thang.

## Đứng ngay trên ranh giới

Nếu $\rho(A)$ đúng bằng $1$ thì sao? Lúc ấy chỉ riêng con số này chưa quyết định được gì.

| Tấm biển có $\rho=1$ | Căn phòng nghe thấy gì |
|---|---|
| Hai hàng $\frac12$, $0$ và $0$, $1$ | Mặt số thứ nhất tắt dần, mặt số thứ hai đứng yên |
| Hai hàng $0$, $-1$ và $1$, $0$ | Quay một góc vuông: sau 4 nhịp cú đẩy trở lại như cũ |
| Hai hàng $1$, $1$ và $0$, $1$ | Một cầu thang: cú đẩy $(0;1)$ thành $(k;1)$, lớn mãi |


## Nhịp nào cũng gõ

Tiếng vọng biết tắt thì có chỗ dùng. Giả sử nhịp nào bà Dunmirra cũng gõ thêm một cái $(0;1)$, trong lúc những tiếng cũ vẫn còn vang trong phòng. Tiếng ồn có chất đống lên mãi không?

Không. Mặt số thứ nhất gom hết các số trong bảng đầu tiên: $0+8+8+6+4+2{,}5+1{,}5$ là $30$ sau bảy lần gõ, phần còn lại chẳng đáng bao nhiêu. Mặt số thứ hai gom $1+\frac12+\frac14+\cdots=2$. Cũng có thể tìm ra số cuối cùng mà không phải cộng. Khi căn phòng đã ổn định ở $\mathbf x$, thêm một nhịp và một cú gõ $\mathbf c$ thì chẳng có gì thay đổi nữa: $\mathbf x=A\mathbf x+\mathbf c$. Mặt số thứ hai cho $y=\frac12y+1$, nên $y=2$. Mặt số thứ nhất cho $x=\frac12x+8\cdot2$, nên $x=32$.

![Hình 5. Mặt số thứ nhất khi nhịp nào cũng có một cú gõ. Nó leo dần tới 32 và luôn ở phía dưới.](figs/05-vi.svg)

Viết bằng ký hiệu thì $(I-A)\mathbf x=\mathbf c$, trong đó $I$ là tấm biển chẳng làm gì cả. Vậy tổng của tất cả các tiếng vọng là một ma trận nghịch đảo:

$$I+A+A^2+A^3+\cdots=(I-A)^{-1}=\begin{pmatrix}2&32\\0&2\end{pmatrix}$$

Đó là **chuỗi Neumann**, đúng cho mọi tấm biển có $\rho(A)<1$. Với các con số thì đây là chỗ quen cũ: $1+\frac12+\frac14+\cdots$ bằng $1/(1-\frac12)=2$.

Đọc ngược từ phải sang trái, ta có một phương pháp. Muốn giải $\mathbf x=A\mathbf x+\mathbf c$, cứ bắt đầu từ một $\mathbf x$ bất kỳ, thay vào vế phải, rồi lại thay, hết lần này đến lần khác. Phần sai chỉ bị $A$ đẩy đi chứ không nhận thêm cú gõ nào, vì nghiệm đúng cũng nhận đúng những cú gõ ấy. Vậy phần sai chính là một tiếng vọng, và nó sẽ tắt. Khởi đầu dở thì chỉ tốn thêm vài nhịp. Ngày nào cũng có những hệ phương trình rất lớn được giải theo cách này.

## Con đường đã đi

![Hình 6. Từ một nhịp đến đường dài.](figs/06-vi.svg)

::: {.verse}
**Người ngồi ở cầu thang**

| Cậu nghe nhịp một ầm vang,
|     Nhịp hai vừa dứt, vội vàng chạy ra.
| Ngồi thang ôm mũ, lo xa:
|     "Cứ đà này mãi, mái nhà tính sao?"
|
| Phòng kia chẳng sập chỗ nào,
|     Tiếng vơi từng nửa, rơi vào lặng im.
| Tiếng tan hẳn, bạn đi tìm:
|     Một người ôm mũ, im lìm cuối thang.
:::

Oliver trở vào, lại ngồi xuống cái ghế gần cửa. Căn phòng nói đúng về tấm biển của mình, chuyện ấy không còn gì phải bàn. Nhưng nãy giờ mọi người vẫn đọc hai mặt số dưới ánh đèn lờ mờ, mà trên mặt kính của một mặt số lại có con bướm đêm đang bò. Nếu cỗ máy thì đúng, còn con số người ta đọc được lại sai một chút, thì sao?

## Bí mật toán học

> **Bán kính phổ.** Với ma trận phức cỡ $n\times n$, $\rho(A)$ là số $\lvert\lambda\rvert$ lớn nhất trong các trị riêng $\lambda$ của $A$. Với mọi chuẩn toán tử ta có $\rho(A)\le\lVert A\rVert$, và với mỗi $\varepsilon>0$ có một chuẩn toán tử sao cho $\lVert A\rVert\le\rho(A)+\varepsilon$.
>
> **Công thức Gelfand.** Với mọi chuẩn trên các ma trận, $\rho(A)=\lim\limits_{k\to\infty}\lVert A^k\rVert^{1/k}$.
>
> **Đường dài.** $A^k\to0$ khi và chỉ khi $\rho(A)<1$.
>
> **Chuỗi Neumann.** Nếu $\rho(A)<1$ thì $I-A$ khả nghịch và
> $$(I-A)^{-1}=\sum_{k=0}^{\infty}A^k$$
> Phép lặp $\mathbf x_{k+1}=A\mathbf x_k+\mathbf c$ hội tụ về $(I-A)^{-1}\mathbf c$, dù bắt đầu từ đâu.

Cách đọc các ký hiệu: $\varepsilon$ là một số dương nhỏ tùy ý. $A^0$ là $I$. Ký hiệu $\lim$ chỉ con số mà các giá trị tiến tới, gần đến mức nào cũng được, miễn là $k$ đủ lớn. Ở đây ma trận thực cũng được coi là ma trận phức, nên phải kể cả các trị riêng phức của nó.

Vì sao $\rho(A)\le\lVert A\rVert$ cũng đúng với một trị riêng phức $\lambda$ của tấm biển thực? Hãy nhân vector riêng của nó lần lượt với mọi số phức có cỡ $1$, mỗi lần chỉ giữ lại phần thực của các số. Ta được một vòng khép kín gồm những cú đẩy thực, và một nhịp biến mỗi cú trong vòng thành $\lvert\lambda\rvert$ lần một cú khác cũng trong vòng. Lấy cú lớn nhất của vòng, có cỡ $m$. Khi ấy $\lvert\lambda\rvert\,m$ là cỡ của câu trả lời cho một cú đẩy có cỡ không quá $m$, nên không vượt quá $\lVert A\rVert\,m$.

Vì sao chuỗi lại cho ma trận nghịch đảo? Nhân $I+A+\cdots+A^{m-1}$ với $I-A$. Mọi số hạng ở giữa triệt tiêu nhau, chỉ còn $I-A^m$. Phần này tiến về $I$ vì $A^m\to0$. Còn chuyện chuỗi có giới hạn thì suy ra từ cây thước cho chuẩn $q<1$: số hạng thứ $k$ không vượt quá $q^k$ nhân với một hằng số.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Chuẩn của tấm biển | Nhịp đầu to nhất | Lời hứa cho một nhịp |
| Bán kính phổ | Hệ số quyết định đoạn cuối | Biết tiếng ồn có tắt không |
| Đổi đơn vị | Ví tiền đếm theo cọc 64 đồng | Thấy nhịp nào cũng nhỏ đi |
| Công thức Gelfand | Hệ số mỗi nhịp hạ dần về rô | Nghe ra rô bằng bất cứ cây thước nào |
| Ranh giới $\rho=1$ | Một vòng quay, một cầu thang | Biết lúc nào phải xem kỹ hơn |
| Chuỗi Neumann | Nhịp nào cũng gõ | Giải phương trình bằng cách chờ |

## Thử nghĩ xem

1. Tìm $\rho$ của tấm biển có hai hàng $0{,}9$, $5$ và $0$, $0{,}2$. Tiếng vọng của nó có tắt không? Tổng hàng lớn nhất là bao nhiêu?
2. Một tấm biển có hai hàng $0$, $\frac12$ và $\frac12$, $0$. Sau hai nhịp nó làm gì? Hãy tìm tổng $I+A+A^2+\cdots$, hoặc nếu thích hơn thì tìm nghịch đảo của $I-A$.
3. Nếu mặt số thứ nhất đếm theo cọc $800$ thì tấm biển trong truyện ghi những số nào, và tổng hàng lớn nhất là bao nhiêu?

::: {.answers}
**Lời giải.** 1. Dưới đường chéo chính là số $0$, nên hai trị riêng là $0{,}9$ và $0{,}2$, và $\rho=0{,}9$. Tiếng vọng có tắt, dù tổng hàng lớn nhất là $5{,}9$. 2. Sau hai nhịp cú đẩy còn một phần tư. Các lũy thừa chẵn cộng lại thành $1+\frac14+\frac1{16}+\cdots=\frac43$ trên đường chéo chính, các lũy thừa lẻ cho một nửa số ấy, $\frac23$, ở hai góc còn lại. Vậy nghịch đảo có hai hàng $\frac43$, $\frac23$ và $\frac23$, $\frac43$. 3. Số ở góc là $\frac8{800}=0{,}01$, nên hai hàng là $0{,}5$, $0{,}01$ và $0$, $0{,}5$, tổng hàng lớn nhất là $0{,}51$.
:::

## Ghi chú lịch sử

**Người gác cửa.** Israil Gelfand lên Moskva năm 1930, lúc 16 tuổi, khi chưa học xong bậc trung học. Ông làm đủ việc, trong đó có việc gác cửa ở thư viện Lenin, và bắt đầu dạy toán sơ cấp ở các lớp buổi tối. Năm 1935 ông trình luận án thứ nhất. Luận án sau, năm 1938, chứa lý thuyết về các vành định chuẩn giao hoán, cho thấy những mối liên hệ chặt chẽ giữa giải tích hàm và giải tích cổ điển. Trong một vành định chuẩn, người ta vừa nhân được các đối tượng với nhau, vừa đo được cỡ của chúng, giống như với những tấm biển trong truyện.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Israil Moiseevich Gelfand", MacTutor History of Mathematics, Đại học St Andrews.*
