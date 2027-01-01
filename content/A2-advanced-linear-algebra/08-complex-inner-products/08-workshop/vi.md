---
title: Xưởng thực hành của bác thợ làm thước
form: 2
quote: "Xin gấp bản giấy thôi. Tôi bằng đồng, mà vị khách lần trước thì khỏe lắm."
by: "Một tấm biển, nói với người đang cầm nó lên"
---

Bác thợ làm thước đi thang máy lên trên lấy dầu thắp đèn. Trên bàn đo, bác để lại một hộp diêm, một tờ giấy mỏng, một cây bút và hai chiếc hộp có mặt số chưa ai đo. Một ngọn đèn vẫn còn sáng. Chừng ấy là đủ cho ba thí nghiệm, miễn là đừng ai quẹt diêm.

## Phòng thí nghiệm

### 1. Hai chiếc kim vuông góc

Trên bàn có hai chiếc hộp dẹt, mỗi hộp hai mặt số. Ở hộp bên trái, hai kim chỉ $1$ và $i$, và cứ để yên như thế. Ở hộp bên phải, kim thứ nhất chỉ $1$, còn kim thứ hai thì quay được, độ dài lúc nào cũng là $1$. Quay đến một chỗ nào đó thì hai chiếc hộp vuông góc với nhau, và khi ấy cây thước chỉ $0$.

::: {.play #crossed-hands}
![](figs/01-vi.svg)

**Chiếc kim quay được phải chỉ về đâu để cây thước chỉ $0$?** Hãy nói to câu trả lời của bạn: sang phải, lên trên, sang trái hay xuống dưới. Rồi mới quay kim. Sau đó cất chiếc gương đi và tìm số $0$ thêm một lần nữa.

Không có máy thì làm trên giấy. Cây thước soi gương các số bên trái, nhân từng cặp với các số bên phải rồi cộng lại. Hãy vẽ chiếc hộp bên phải bốn lần, với kim ở $1$, $i$, $-1$ và $-i$, rồi tính bốn kết quả. Sau đó làm lại mà không dùng gương.
:::

Đây là kết quả. Đoán xong hãy đọc.

| Kim quay được | Thước có gương | Quy tắc cũ, không có gương |
|---|---|---|
| sang phải, $1$ | $1-i$ | $1+i$ |
| lên trên, $i$ | $2$ | $\mathbf 0$ |
| sang trái, $-1$ | $1+i$ | $1-i$ |
| xuống dưới, $-i$ | $\mathbf 0$ | $2$ |

Khi có gương, hai chiếc hộp vuông góc nếu hai kim thứ hai chỉ ngược hướng nhau. Khi ấy tích thứ hai là $-1$, vừa đủ triệt tiêu số $1$ của cặp mặt số đầu. Nếu hai kim cùng hướng thì hai hộp giống hệt nhau, và thước chỉ $2$, bình phương độ dài của chúng. Quy tắc cũ thì ngược đời. Nó tìm thấy góc vuông ở chỗ hai hộp giống hệt nhau, tức là theo nó, một mũi tên có thể vuông góc với chính mình. Đó chính là chiếc hộp không nhét vừa ngăn tủ.

Ở khoảng giữa bốn hướng ấy, thước chỉ những số nằm giữa, không bao giờ chỉ $0$. Nếu $b$ là số trên mặt số quay được thì thước chỉ $1-ib$, và số này chỉ bằng $0$ khi $b=-i$.

### 2. Vòng diêm

Đặt một que diêm lên bàn. Đặt que tiếp theo sao cho gốc của nó chạm đầu que trước, nhưng rẽ trái một phần tư vòng. Cứ thế mà làm. Sau bốn que bạn về lại chỗ xuất phát, giống như bốn tiếng gõ của đường ống. Giờ đổi sang góc khác: sau mỗi que rẽ hai phần năm vòng, tức là $144$ độ. Bạn có về lại chỗ xuất phát không? Sau mấy que? Còn nếu mỗi lần rẽ ba phần tám vòng, $135$ độ? Hãy ghi câu trả lời lên hộp diêm.

Muốn có góc cho đúng, bạn gấp sẵn một dải giấy theo góc ấy rồi đặt dải giấy vào từng góc rẽ. Đây là kết quả. Đoán xong hãy đọc.

| Rẽ sau mỗi que | Về lại chỗ cũ sau | Cả thảy rẽ mấy vòng |
|---|---:|---:|
| $1/4$ | $4$ que | $1$ |
| $1/5$ | $5$ que | $1$ |
| $2/5$ | $5$ que | $2$ |
| $3/8$ | $8$ que | $3$ |
| $1/3$ | $3$ que | $1$ |

![Hình 1. Năm que diêm, mỗi lần rẽ một phần năm vòng, và năm que, mỗi lần rẽ hai phần năm vòng. Đường thứ hai đi đủ hai vòng mới khép lại.](figs/02-vi.svg)

Lý do nằm ở tổng $S=1+q+q^2+\dots$ trong câu chuyện về tiếng ồn. Ở đây $q$ là góc rẽ từ que này sang que kế tiếp. Nếu $N$ que gộp lại rẽ đủ một số nguyên vòng thì $q^N=1$, và nhân với $q$ chỉ làm mỗi que nhảy vào chỗ của que sau nó. Vậy $qS=S$, nên $S=0$. Nếu số vòng không nguyên thì $qS$ khác $S$, và ta không ở chỗ xuất phát. Điều này cũng cho thấy ít que hơn thì vòng chưa khép lại.

### 3. Gấp tấm biển

Chép ba tấm biển này lên giấy mỏng, chữ to và đậm để nhìn được từ mặt sau. Mỗi tấm là của một cỗ máy.

$$P=\begin{pmatrix}2&1+i&0\\1-i&5&3i\\0&-3i&1\end{pmatrix}$$

$$Q=\begin{pmatrix}2&1+i&0\\1+i&5&3i\\0&3i&1\end{pmatrix}\qquad R=\begin{pmatrix}2&1+i&0\\1-i&5i&3\\0&3&1\end{pmatrix}$$

Cỗ máy nào đổi bên ở cây thước mà không ai hay biết? Bạn đoán đi đã. Rồi gấp từng tờ theo đường chéo chính, từ góc trên bên trái xuống góc dưới bên phải, và giơ lên trước ngọn đèn.

![Hình 2. Nếp gấp chạy theo đường chéo chính. Các mũi tên ngắn hai đầu chỉ ra hai trong ba cặp số sẽ chạm vào nhau.](figs/03-vi.svg)

Đoán xong hãy đọc tiếp. Hai số chạm vào nhau phải là ảnh trong gương của nhau, còn số nằm trên nếp gấp thì chạm vào chính nó.

| Tấm biển | Số nào chạm số nào | Là máy bạn của chính nó? |
|---|---|---|
| $P$ | $1+i$ và $1-i$, $0$ và $0$, $3i$ và $-3i$ | phải |
| $Q$ | $1+i$ và $1+i$, $3i$ và $3i$ | không |
| $R$ | cặp nào cũng khớp, nhưng $5i$ nằm trên nếp gấp | không |

Chỉ cần một mũi tên là kiểm tra được dòng cuối. Lấy $v=(0,1,0)$. Khi đó $Rv=(1+i,\ 5i,\ 3)$, và giữa $v$ và $Rv$ thước chỉ $5i$. Với một cỗ máy là máy bạn của chính nó thì số này phải là số thực.

## Câu đố

Mấy câu đầu thì dễ. Đến hai câu cuối, bạn nên kéo ghế lại mà ngồi.

1. Mũi tên $(1+i,\ 2,\ -i)$ dài bao nhiêu?
2. Với số $z$ nào thì $(1,z)$ vuông góc với $(2,i)$?
3. Hai mũi tên đều dài $2$, và nghe nói thước chỉ $3-4i$ giữa chúng. Có thể như thế không?
4. Một đồng hồ đo chỉ $\varphi(v)=2v_1+iv_2$. Mũi tên $a$ nào giấu trong đó, để $\varphi(v)=\langle a,v\rangle$ với mọi $v$?
5. Viết tấm biển của máy bạn của $T=\begin{pmatrix}i&2\\0&1-i\end{pmatrix}$.
6. Cỗ máy "đổi chỗ" tráo hai số của một mũi tên cho nhau. Hãy chứng tỏ cỗ máy $H=\frac12\begin{pmatrix}1+i&1-i\\1-i&1+i\end{pmatrix}$ là unita. Rồi cho một mũi tên đi qua nó hai lần.
7. Chưa cần tính, hãy nói các trị riêng của $A=\begin{pmatrix}1&2i\\-2i&1\end{pmatrix}$ là loại số gì. Sau đó tìm chúng, mỗi trị riêng kèm một vector riêng.
8. Đường ống gõ $2,0,2,0$. Bốn phần của tiếng ồn này là gì? Vì sao có hai phần bằng $0$?
9. Một cỗ máy vừa là unita, vừa là máy bạn của chính nó. Cho nó chạy hai lần thì sao? Nó có thể có những trị riêng nào? Hãy tìm một cỗ máy như thế mà trên tấm biển có chữ $i$.

::: {.answers}
**Lời giải.**

1. Bình phương độ lớn của các số là $2$, $4$ và $1$, vậy độ dài là $\sqrt7$.
2. Với $z=-2i$. Thước chỉ $2+\bar z\,i$, và số này bằng $0$ khi $\bar z=2i$.
3. Không. Số $3-4i$ có độ lớn $5$, mà theo bất đẳng thức Cauchy-Schwarz thì số thước chỉ có độ lớn nhiều nhất là $2\cdot2=4$.
4. $a=(2,-i)$. Thước lấy liên hợp ở bên trái, nên trong mũi tên các hệ số phải là ảnh trong gương.
5. Lật rồi soi gương: $T^*=\begin{pmatrix}-i&0\\2&1+i\end{pmatrix}$.
6. Mỗi cột có bình phương độ dài $\frac{2+2}4=1$. Giữa hai cột, thước chỉ $\frac14\left((1-i)^2+(1+i)^2\right)=\frac14(-2i+2i)=0$. Vậy $H$ là unita. Đi qua hai lần thì được $H^2=\begin{pmatrix}0&1\\1&0\end{pmatrix}$, tức là máy đổi chỗ. Có thể gọi $H$ là "nửa lần đổi chỗ". Không cỗ máy nào chỉ có số thực làm được việc này: định thức của máy đổi chỗ là $-1$, mà bình phương của một số thực không bao giờ bằng $-1$.
7. Gấp theo đường chéo thì $2i$ chạm $-2i$, và các số trên nếp gấp là số thực. Vậy các trị riêng là số thực. Từ $(1-\lambda)^2-4=0$ ta được $3$ và $-1$, với hai vector riêng $(i,1)$ và $(-i,1)$. Giữa chúng, thước chỉ $(-i)(-i)+1=0$.
8. $X=(2,0,2,0)$, và hai bên đều có tổng bình phương $4+4$. Tiếng ồn này mới hai tiếng đã lặp lại. Sau hai tiếng, kim của $f_1$ và của $f_3$ quay được nửa vòng và đứng ở chỗ đối diện, nên phần do hai tiếng đầu góp vào bị hai tiếng sau triệt tiêu.
9. Từ $T^*T=I$ và $T^*=T$ suy ra $T^2=I$: chạy hai lần thì mọi thứ trở lại như cũ. Nếu $Tv=\lambda v$ thì $\lambda^2=1$, nên trị riêng chỉ có thể là $1$ hoặc $-1$. Một ví dụ là $\begin{pmatrix}0&-i\\i&0\end{pmatrix}$.
:::

## Sổ tay của cả chương

| Câu hỏi | Câu trả lời của chương | Chỗ cần cẩn thận |
|---|---|---|
| Mũi tên có số phức dài bao nhiêu? | Soi gương một thừa số: $\lVert v\rVert^2=\langle v,v\rangle$ | Ở bàn đo này soi bên trái, nhiều sách soi bên phải |
| Làm sao có được thanh đo? | Bào đi hình chiếu, rồi đưa về độ dài $1$ | Thanh đo đứng ở bên trái cây thước |
| Trong đồng hồ đo có gì? | Một mũi tên $a$ với $\varphi(v)=\langle a,v\rangle$ | Chỉ chắc chắn khi số chiều hữu hạn |
| Máy bạn làm gì? | $\langle T^*u,v\rangle=\langle u,Tv\rangle$; lật tấm biển rồi soi gương | Tấm biển phải viết theo các thanh đo |
| Máy nào giữ mọi độ dài? | Máy unita, $U^*U=I$ | Khi số chiều hữu hạn thì cũng có $UU^*=I$ |
| Máy nào chỉ có trị riêng thực? | Chẳng hạn mọi máy có $T^*=T$ | Chỉ lật thì chưa đủ, phải soi gương |
| Tháo rời một tiếng ồn bằng cách nào? | Dùng những thanh đo biết quay | Hệ số $\frac1{\sqrt N}$ mỗi sách đặt một kiểu |

::: {.verse}
**Quy tắc của cây thước**

| Muốn hay dài ngắn bao nhiêu,
| Soi gương một phía là điều đầu tiên.
| Kim nào với ảnh kề bên,
| Nhân nhau là hết ưu phiền số âm.
|
| Máy đi sang trái âm thầm,
| Bạn vào thế chỗ, chẳng nhầm một ly.
| Máy mà giống bạn y xì,
| Trị riêng đều thực, chữ i không còn.
|
| Tiếng ồn là những vòng tròn,
| Kim nhanh, kim chậm, bon bon cả đêm.
| Mỗi kim ghép một thanh kèm,
| Từng thanh đo một, biết thêm từng phần.
:::

## Cánh cửa tiếp theo

Cây thước bây giờ đã tốt rồi. Dưới chút ánh đèn cuối cùng, Alice xem lại các cỗ máy trong chương và hỏi từng máy về các vector riêng của nó. Chúng có làm thành hai thanh đo vuông góc được không?

| Cỗ máy | Các vector riêng | Cây thước giữa chúng |
|---|---|---|
| tấm biển $A$ có chữ $i$ (8.6) | $(i-1,1)$ và $(1-i,2)$ | $0$ |
| cỗ máy mới $U$ (8.5) | $(1,1)$ và $(1,-1)$ | $0$ |
| bếp lò $T$ (8.4) | $(1,0)$ và $(i,1)$ | $i$ |
| cỗ máy cũ $L$ (8.5) | chỉ có $(1,0)$ và các bội của nó | không có mũi tên thứ hai |

Hai máy đầu, cùng với cỗ máy dồn các tiếng gõ lên một chỗ, có thanh đo của riêng mình. Hai máy kia thì không. Máy $A$ là máy bạn của chính nó, nhưng $U$ thì không, mà cỗ máy dồn tiếng gõ cũng không. Vậy ba cỗ máy này có điểm gì chung, và có thể nhìn tấm biển mà biết được điều đó trước khi đi tìm một vector riêng nào không?
