---
title: Lật đến khi toàn mặt sấp
form: 2
quote: "Chưa ai hỏi tôi muốn được luộc thế nào."
by: "Một quả trứng, lúc sang phút thứ tư"
---

Bác Corbren luộc trứng bằng ba đồng xu. Gió biển mặn đã ăn cụt kim của mọi chiếc đồng hồ ở cầu cảng, nhưng chẳng làm gì nổi mấy đồng xu.

Ba đồng xu nằm thành hàng trên bậu cửa sổ, ngay phía trên chiếc bếp nhỏ. Vị trí của chúng được đếm từ trái sang: 1, 2, 3. Cứ đúng một phút, một viên bi chạy hết vòng dài quanh phòng rồi gõ vào chuông. Mỗi lần chuông kêu, bác Corbren đi một nước.

**Đếm số đồng xu đang ngửa. Nếu có $k$ đồng ngửa thì lật đồng xu ở vị trí $k$. Nếu không còn đồng nào ngửa thì trứng chín.** Số đồng ngửa không bao giờ vượt quá số đồng xu, nên lúc nào cũng có đồng xu ở vị trí $k$.

![Hình 1. Một nước đi. Có hai đồng ngửa (N), nên đồng ở vị trí 2 bị lật. Bây giờ đồng ấy sấp (S).](figs/01-vi.svg)

Hôm ấy phải luộc ba quả, và giáo sư Abel dặn cho ông một quả thật chín. Hôm trước, bác Corbren móc túi ra sao thì đặt xu y như vậy, và quả trứng của giáo sư chảy tràn lên tập giấy ghi chép.

Bạn hãy xếp ba đồng xu thành hàng mà thử. Bắt đầu kiểu nào cũng dừng chứ? Và mất bao nhiêu phút?

## Quả trứng sáu phút

Alice đặt đồng thứ nhất sấp, hai đồng sau ngửa, $\text{SNN}$. Trứng thả vào nồi, và sau mỗi tiếng chuông cả nhóm ghi lại hàng xu.

| Phút | Hàng xu | Số đồng ngửa, $k$ | Ngửa ở vị trí | Tổng các vị trí ấy, $P$ |
|---:|---|---:|---|---:|
| 0 | SNN | 2 | 2, 3 | 5 |
| 1 | SSN | 1 | 3 | 3 |
| 2 | NSN | 2 | 1, 3 | 4 |
| 3 | NNN | 3 | 1, 2, 3 | 6 |
| 4 | NNS | 2 | 1, 2 | 3 |
| 5 | NSS | 1 | 1 | 1 |
| 6 | SSS | 0 | không có | 0 |

Sau sáu phút thì trứng chín. Nhưng làm sao biết trước được? Số đồng ngửa chẳng nói gì. Lúc đầu là $2$, đến phút thứ ba lại là $3$, còn nhiều hơn lúc đầu. Alice nghĩ rằng đồng ngửa nằm xa về bên phải có lẽ đáng kể hơn, nên cô cộng các vị trí lại. Tổng này cũng giảm, rồi tăng, rồi lại giảm, và ở phút thứ ba thì lớn hơn mọi lúc trước đó.

Thế là hai bạn chơi thử cả tám kiểu xếp ba đồng xu. Kiểu nào cũng có lúc dừng, và gộp lại thì thành một bức tranh: một dòng sông có một nhánh phụ.

![Hình 2. Cả tám hàng xu, mỗi mũi tên là một nước đi. Số ghi bên dưới là số phút cho đến khi mọi đồng xu đều sấp.](figs/02-vi.svg)

Nếu được nhìn vào dòng sông thì biết hết: $0$, $1$, $2$, $3$, $3$, $4$, $5$ và $6$ phút, cộng lại là $24$. Vậy ai nhắm mắt thả ba đồng xu thì trung bình phải đợi $24:8=3$ phút. Nhưng bốn đồng xu có $16$ kiểu, mười đồng xu có $1024$ kiểu, chẳng ai muốn vẽ ngần ấy chỉ vì một quả trứng. Liệu chỉ nhìn hàng xu thôi có đọc ra được số phút không?

## Một đồng ngửa giá bao nhiêu

Thứ cần tìm là một nửa bất biến rất đặc biệt: số phút còn lại. Cứ sau mỗi nước đi, số này giảm **đúng một đơn vị**, nên dùng làm đồng hồ được. Hai bạn đã biết chiếc đồng hồ này phải chỉ bao nhiêu. Chỉ còn chưa biết tính số ấy từ hàng xu ra sao.

Hai bạn bắt đầu với những hàng có đúng một đồng ngửa. Ở vị trí 1 thì mất $1$ phút, ở vị trí 2 mất $3$ phút, ở vị trí 3 mất $5$ phút. Đó là các số lẻ, và đồng ngửa ở vị trí $p$ có giá $2p-1$ phút.

"Vậy hai đồng ngửa ở vị trí 2 và 3 mất ba với năm, là tám phút," Oliver nói.

Thực ra là sáu. Thế là hai bạn so sánh luôn cả những hàng khác.

| Hàng xu | Tính giá từng đồng | Thực ra mất | Bớt được |
|---|---:|---:|---:|
| NNS | $1+3=4$ | 2 | 2 |
| NSN | $1+5=6$ | 4 | 2 |
| SNN | $3+5=8$ | 6 | 2 |
| NNN | $1+3+5=9$ | 3 | 6 |

Hai đồng ngửa thì bớt được hai phút, nằm ở đâu cũng vậy. Ba đồng ngửa bớt được sáu phút, mà trong ba đồng có ba cặp: 1 với 2, 1 với 3, 2 với 3. Vậy có vẻ cứ mỗi cặp đồng ngửa bớt được hai phút.

Vì sao lại là hai? Nếu chỉ có đồng ở vị trí 2 ngửa thì cuộc chơi là SNS, NNS, NSS, SSS. Đồng ở vị trí 1 bị lật lên rồi lại bị lật xuống, riêng việc ấy đã mất hai trong ba phút. Còn ở hàng SNN, đồng ngửa ở vị trí 3 cũng được đếm, nên ngay từ đầu $k$ đã là $2$, và đồng ở vị trí 2 bị lật luôn. Đồng ở vị trí 1 không phải động đến, thế là bớt được hai phút. Sau đó đồng ngửa ở vị trí 3 vẫn mất đủ năm phút.

![Hình 3. Giá của từng đồng ngửa, tính bằng phút, và phần bớt nhờ các cặp. Mỗi cung nối một cặp và bớt hai phút.](figs/03-vi.svg)

::: {.verse}
**Giá một đồng ngửa**

| Đồng ba: năm phút mới xong,
| Đồng hai: ba phút, ngồi không cũng dài.
| Cộng vào là tám, chẳng sai,
| Mà sao sáu phút đã nhai trứng rồi?
| Hai đồng cùng ngửa thành đôi,
| Mỗi đôi bớt được hai hồi chuông kêu.
:::

Bây giờ ta viết cho gọn. Nếu $k$ đồng ngửa có tổng các vị trí là $P$ thì cộng các giá $2p-1$ lại được $2P-k$. Mỗi đồng trong $k$ đồng ngửa ghép cặp với $k-1$ đồng kia. Đếm như thế thì cặp nào cũng được đếm hai lần, và vừa khéo, vì mỗi cặp bớt hai phút. Vậy số phút bớt được là $k(k-1)=k^2-k$:

$$(2P-k)-(k^2-k)=2P-k^2$$

Hai lần tổng các vị trí ngửa, trừ đi bình phương của số đồng ngửa. Với hàng đầu tiên SNN, ta có $2\cdot5-2^2=6$.

## Vì sao lần nào cũng bớt đúng một

Công thức khớp với tám hàng xu. Đó là lý do tốt để tin, nhưng chưa nói được gì về hàng thứ chín có bốn đồng xu. Vậy ta xét chính nước đi. Giả sử có $k$ đồng ngửa, trong một hàng dài bao nhiêu cũng được. Ta lật đồng ở vị trí $k$, và đồng ấy đang ngửa hoặc đang sấp.

| Đồng ở vị trí $k$ | $2P$ | $k^2$ | $2P-k^2$ |
|---|---|---|---|
| đang ngửa, lật thành sấp | giảm $2k$ | thành $(k-1)^2$, giảm $2k-1$ | giảm 1 |
| đang sấp, lật thành ngửa | tăng $2k$ | thành $(k+1)^2$, tăng $2k+1$ | giảm 1 |

Vì sao các bình phương thay đổi như vậy? Nhìn vào bảng ô vuông nhỏ thì thấy ngay.

![Hình 4. Từ 3 · 3 xuống 2 · 2 mất đi một viền gồm 5 ô. Từ 2 · 2 lên 3 · 3 viền 5 ô ấy quay lại. Nói chung, phần viền giữa hình k · k và hình vuông nhỏ hơn kế nó có 2k − 1 ô.](figs/04-vi.svg)

Lấy $k=3$ và đồng ở vị trí 3 đang ngửa. Khi đó $2P$ giảm $6$. Bình phương là phần bị trừ đi, mà bình phương giảm từ $9$ xuống $4$, nên ta trừ ít hơn trước $5$ đơn vị. Gộp lại là $-6+5=-1$. Nếu đồng ở vị trí 3 đang sấp thì $2P$ tăng $6$, còn bình phương tăng từ $9$ lên $16$, nên ta phải trừ thêm $7$: $6-7=-1$. Với $k$ nào khác cũng vậy: $-2k+(2k-1)=-1$ và $2k-(2k+1)=-1$. Không có loại nước đi thứ ba.

Đây là quả trứng đầu tiên, xem lại từ đầu. $2P$ và $k^2$ lúc lên lúc xuống, còn cột cuối cùng chỉ có xuống.

| Phút | Hàng xu | $2P$ | $k^2$ | $2P-k^2$ |
|---:|---|---:|---:|---:|
| 0 | SNN | 10 | 4 | 6 |
| 1 | SSN | 6 | 1 | 5 |
| 2 | NSN | 8 | 4 | 4 |
| 3 | NNN | 12 | 9 | 3 |
| 4 | NNS | 6 | 4 | 2 |
| 5 | NSS | 2 | 1 | 1 |
| 6 | SSS | 0 | 0 | 0 |

Còn thiếu một điều. Liệu con số ấy có tụt xuống đến $0$ hay thấp hơn nữa trong khi vẫn còn đồng ngửa không? Không thể. Nếu có $k$ đồng ngửa thì vị trí của chúng là $k$ số khác nhau kể từ 1, nên tổng ít nhất là $1+2+\cdots+k$. Hai lần tổng này là $k(k+1)$, như Hình 5 cho thấy. Vậy $2P-k^2$ ít nhất là $k^2+k-k^2=k$. Chừng nào còn dù chỉ một đồng ngửa, đồng hồ còn chỉ ít nhất $1$.

![Hình 5. Hai cầu thang bằng nhau 1 + 2 + 3 + 4 ghép kín một hình chữ nhật 4 · 5. Vậy hai lần tổng 1 + 2 + ... + k bằng k(k + 1).](figs/05-vi.svg)

Tóm lại, mỗi phút đồng hồ giảm một, chỉ về $0$ khi mọi đồng xu đều sấp, và trước đó thì không bao giờ ngừng. **Ngay lúc đầu, con số trên đồng hồ cho biết chính xác sẽ mất bao nhiêu phút.**

## Bốn đồng xu và quả trứng thật chín

Từ đó bác Corbren luộc trứng theo yêu cầu được. Cho Alice, bác xếp NSN, tức là $2\cdot4-2^2=4$ phút, và chuông kêu đúng lúc lòng trắng đã đông mà lòng đỏ còn dẻo. Giáo sư thì muốn mười phút. Ba đồng xu không bao giờ quá sáu phút, nên bác lấy thêm đồng thứ tư trong hộp trà.

![Hình 6. Cả mười sáu hàng bốn đồng xu và số phút của từng hàng. Ở mỗi hàng, đồng trên cùng nằm ở vị trí 1. Trung bình là 5 phút, lâu nhất là hàng SSNN, mất 10 phút.](figs/06-vi.svg)

Hàng SSNN mất $2\cdot(3+4)-2^2=10$ phút. Còn nếu cứ thả đại bốn đồng xu thì trung bình phải đợi bao lâu? Hãy nhìn vào giá. Mỗi đồng ngửa có giá $1$, $3$, $5$ hay $7$ phút, và nửa số hàng có đồng ngửa ở đúng vị trí ấy. Sáu cặp, mỗi cặp bớt hai phút, nhưng chỉ bớt khi cả hai đồng cùng ngửa, mà điều này xảy ra ở một phần tư số hàng. Vậy trung bình là

$$\tfrac12(1+3+5+7)-\tfrac14\cdot6\cdot2=8-3=5$$

Với ba đồng xu, tính tương tự được $4{,}5-1{,}5=3$, đúng như ở dòng sông.

## Con đường đã đi

Dấu hiệu của loại bài này là câu hỏi "bao lâu". Khi đã hỏi như vậy thì một con số chỉ biết giảm là chưa đủ. Hãy tìm con số giảm đúng một đơn vị sau mỗi nước và chỉ bằng $0$ lúc kết thúc. Muốn tìm ra, ta ghi số nước đi thật của các trường hợp nhỏ, rồi xem những số ấy ghép từ đâu mà thành.

Nhưng không phải lúc nào cũng có một chiếc đồng hồ như thế. Hãy nghĩ đến một chiếc túi chỉ có một quả bóng số 2, lấy quả ấy ra thì được bỏ vào bao nhiêu quả số 1 tùy thích. Từ cùng một lúc đầu, có cuộc chơi chỉ $1$ nước và có cuộc chơi $101$ nước. Không con số nào định trước mà đúng được cho cả hai. Còn những đồng xu của bác Corbren không cho bác chọn lựa gì, nên mỗi hàng xu chỉ ứng với một số phút.

![Hình 7. Chiếc đồng hồ được tìm ra và được kiểm tra thế nào. Ô cuối cùng là điều kiện người ta hay quên.](figs/07-vi.svg)

Sau mười phút, quả trứng của giáo sư được vớt ra. Quả trứng lăn khỏi bàn, nảy lên hai lần mà vẫn nguyên vẹn. Ông hài lòng lắm.

Alice nhặt mấy đồng xu trên bậu cửa sổ. Cả mười sáu hàng đều chạy về cùng một chỗ kết thúc, chỉ khác nhau thời gian. Nếu một thứ có thể dừng lại ở nhiều chỗ khác nhau thì sao? Liệu từ đầu có nói được là sẽ dừng ở chỗ nào không?

## Bí mật toán học

> **Luật.** Trong một hàng $n$ đồng xu có $k$ đồng ngửa. Nếu $k\ge1$ thì lật đồng ở vị trí $k$. Nếu $k=0$ thì kết thúc.
>
> **Đồng hồ.** Gọi $P$ là tổng các vị trí có đồng ngửa. Mỗi nước đi làm $2P-k^2$ giảm đúng $1$:
>
> $$-2k+(2k-1)=-1,\qquad +2k-(2k+1)=-1$$
>
> **Cái sàn.** Từ $P\ge1+2+\cdots+k=\frac{k(k+1)}2$ suy ra $2P-k^2\ge k$. Vậy đồng hồ chỉ số $0$ khi và chỉ khi đã kết thúc, và lúc đầu đồng hồ chỉ đúng số nước đi.
>
> **Trung bình** trên cả $2^n$ hàng xu là $\dfrac{n(n+1)}4$ nước đi.

Số trung bình tính như trong truyện: một nửa của $1+3+\cdots+(2n-1)=n^2$, trừ đi một phần tư của $n(n-1)$, vì $\frac{n(n-1)}2$ cặp thì mỗi cặp bớt hai nước.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Con số giảm đúng một đơn vị | Tiếng chuông mỗi phút | Biết khi nào xong, thay vì chỉ biết là sẽ xong |
| Trường hợp nhỏ trước đã | Dòng sông có tám hàng xu | Tìm ra đồng hồ phải chỉ bao nhiêu |
| Giá và phần bớt | 1, 3, 5 phút, mỗi cặp bớt hai | Ghép công thức từ những mảnh đơn giản |
| Kiểm tra cả hai loại nước đi | Viền ô vuông nhỏ | Biến điều đoán đúng thành điều đã chứng minh |
| Chỉ bằng 0 lúc kết thúc | Hai cầu thang bằng nhau | Chắc chắn đồng hồ không ngừng quá sớm |
| Mỗi cách bắt đầu chỉ một số phút | Chiếc túi có một quả số 2 | Thấy khi nào không thể có chiếc đồng hồ như thế |

## Thử nghĩ xem

1. Hàng NSNS mất bao nhiêu phút? Hãy tính trước rồi mới chơi thử.
2. Oliver muốn một quả trứng tám phút, và cậu có bốn đồng xu. Cậu phải xếp hàng nào?
3. Với mười đồng xu thì hẹn giờ được lâu nhất là bao nhiêu phút?

::: {.answers}
**Lời giải.** 1. Đồng ngửa nằm ở vị trí 1 và 3, nên mất $2\cdot4-2^2=4$ phút: NSNS, NNNS, NNSS, NSSS, SSSS. 2. SNSN, vì $2\cdot(2+4)-2^2=8$. Chỉ có một hàng như vậy. 3. Với một số $k$ đồng ngửa cố định, tổng các vị trí lớn nhất khi các đồng ngửa dồn hết về đầu bên phải. Khi đó $2P=k(21-k)$, vì $k$ vị trí kể từ $10$ trở xuống có trung bình là $\frac{21-k}2$. Đồng hồ chỉ $k(21-k)-k^2=k(21-2k)$. Với $k=5$ ta được $5\cdot11=55$. Bốn đồng ngửa được $52$, sáu đồng ngửa được $54$, các số đồng ngửa khác đều cho ít hơn. Vậy lâu nhất là $55$ phút, với năm đồng sấp rồi đến năm đồng ngửa.
:::

## Ghi chú lịch sử

**Ngân hàng Bath.** Những đồng xu trong truyện là một bài toán của kỳ thi Olympic Toán học Quốc tế năm 2019, tổ chức ở thành phố Bath nước Anh. Trong đề, đó là tiền của Ngân hàng Bath, mỗi đồng một mặt có chữ H, mặt kia có chữ T, và một người tên Harry lật chúng theo đúng luật của bác Corbren. Câu (a) yêu cầu chứng tỏ Harry bắt đầu kiểu nào cũng dừng lại. Câu (b) hỏi số nước đi trung bình trên cả $2^n$ cách bắt đầu. Đề bài cho một ví dụ với ba đồng xu, và ví dụ ấy cũng nằm trong dòng sông của chúng ta: THT, HHT, HTT, TTT, với H là mặt ngửa và T là mặt sấp.

*Nguồn: Olympic Toán học Quốc tế, đề thi ngày thứ hai, 17 tháng 7 năm 2019, Bài 5, imo-official.org.*
