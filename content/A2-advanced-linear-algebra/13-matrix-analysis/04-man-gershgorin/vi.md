---
title: Những vòng tròn phấn
form: 2
quote: "Họ đem tôi ra đánh cược. Chẳng ai hỏi tôi đứng về phe nào."
by: "Một chiếc bánh mì kẹp pho mát"
---

Chiếc bánh mì kẹp vốn là bữa trưa của bà Dunmirra, đốc công Xưởng Tối dưới lòng Thung lũng Cỗ Máy. Bà đặt nó lên bàn để đánh cược. Bà bảo rằng bà sẽ chỉ ra chỗ nằm của ba trị riêng của một tấm biển trước khi Oliver tìm được chúng, chỉ bằng một viên phấn với một sợi dây, và gần như không phải tính gì.

Oliver đã nghe đến chữ "trước" là không ngồi yên được, nên cậu lo gọt bút chì. Cô bé Alice thì muốn hiểu hơn là muốn thắng. Cô ngồi bệt xuống sàn, vì viên phấn đang đi về phía ấy. Giáo sư Abel già được cử làm trọng tài. Ông cầm đồng hồ và không được nhắc bài ai.

## Ba vòng tròn trong nửa phút

Tấm biển là một ma trận. Nó nhận một cú đẩy, ở đây là một bộ ba số, và trả lại một cú đẩy khác. Số $\lambda$ là trị riêng của tấm biển nếu có một cú đẩy $\mathbf v$ khác vector 0 được trả lại đúng bằng $\lambda$ lần chính nó: $A\mathbf v=\lambda\mathbf v$. Về lâu dài, các trị riêng quyết định tấm biển sẽ làm gì, vì thế người ta mới cần biết chúng.

$$A=\begin{pmatrix}10&1&1\\1&5&1\\0&1&1\end{pmatrix}$$

Oliver làm theo cách đã học. Trị riêng là những số $t$ thỏa mãn $\det(tI-A)=0$, và hết một trang giấy, cậu có phương trình:

$$p(t)=t^3-16t^2+63t-40=0$$

Trong lúc đó, bà Dunmirra đã kẻ một đường thẳng dài trên sàn và vạch dấu cho từng số nguyên. Bà xét lần lượt từng hàng. Số trên đường chéo chính cho biết đặt ngón tay ở đâu. Các số còn lại trong hàng, bỏ dấu rồi cộng lại, cho biết sợi dây dài bao nhiêu. Bà quay một vòng tròn rồi sang hàng tiếp theo.

| Hàng | Tâm | Sợi dây | Trải trên đường thẳng |
|---|---:|---|---|
| $10$, $1$, $1$ | 10 | $1+1=2$ | từ 8 đến 12 |
| $1$, $5$, $1$ | 5 | $1+1=2$ | từ 3 đến 7 |
| $0$, $1$, $1$ | 1 | $0+1=1$ | từ 0 đến 2 |

![Hình 1. Mỗi hàng một vòng tròn. Chấm đen là số trên đường chéo chính, nét đậm là sợi dây.](figs/01-vi.svg)

Nửa phút sau bà đứng dậy, phủi tay. Các trị riêng nằm trong đó, bà bảo, mỗi vòng một số.

Oliver cho rằng đó chỉ là đoán mò, có điều đoán bằng hình tròn. Cậu đã có phương trình, nên có thể kiểm tra mà chưa cần giải. Cậu thay hai đầu của mỗi vòng tròn vào và được $p(0)=-40$, $p(2)=30$, rồi $p(3)=32$, $p(7)=-40$, rồi $p(8)=-48$, $p(12)=140$. Với vòng nào thì dấu ở hai đầu cũng trái nhau. Vậy trong mỗi vòng, đồ thị phải đi qua mức $0$, và ở đó có một trị riêng. Ba vòng tròn, ba trị riêng, mà đa thức bậc $3$ thì không có nhiều hơn.

## Giọng to nhất trong cú đẩy

Vì sao lại được như thế? Alice muốn xem tận mắt một trị riêng, và Oliver thử vài số thì gặp ngay: $p(5)=125-400+315-40=0$. Một cú đẩy ứng với nó là $(-1;4;1)$, vì tấm biển biến cú đẩy này thành $(-5;20;5)$.

Hãy coi mỗi số trong cú đẩy là một giọng nói, cỡ của số ấy là độ to của giọng. Giọng to nhất ở đây là số $4$, đứng ở vị trí thứ hai. Vậy ta đọc hàng thứ hai của đẳng thức $A\mathbf v=5\mathbf v$:

$$1\cdot(-1)+5\cdot4+1\cdot1=5\cdot4$$

Số $4$ được nhân với số trên đường chéo chính. Hai giọng kia có thể góp thêm vào, nhưng giọng nào cũng chỉ to nhiều nhất bằng $4$, lại được nhân với $1$ và $1$. Cộng cả hai thì chúng chỉ kéo được kết quả lệch khỏi $5\cdot4$ nhiều nhất là $(1+1)\cdot4$. Chia cho $4$, ta thấy trị riêng cách số trên đường chéo chính nhiều nhất là $2$. Ở đây hai giọng kia còn triệt tiêu lẫn nhau.

Lý lẽ này không dựa vào những con số cụ thể. Lấy một trị riêng $\lambda$ bất kỳ cùng cú đẩy $\mathbf v$ của nó, và gọi $v_i$ là giọng to nhất. Hàng thứ $i$ nói rằng

$$(\lambda-a_{ii})\,v_i=\text{tổng của mọi }a_{ij}v_j\text{ với }j\ne i$$

Ở vế phải, không $v_j$ nào có cỡ lớn hơn $v_i$. Vậy vế phải có cỡ nhiều nhất là $R_i\lvert v_i\rvert$, trong đó $R_i$ là tổng cỡ của các số còn lại trong hàng. Chia cho $\lvert v_i\rvert$, vốn khác $0$, ta được $\lvert\lambda-a_{ii}\rvert\le R_i$. Đó chính là hình tròn vừa vẽ, kể cả phần bên trong, gọi là **đĩa Gershgorin** của hàng $i$. Trị riêng nào cũng nằm trong ít nhất một đĩa.

![Hình 2. Hàng thứ hai với cú đẩy (-1; 4; 1). Thanh số 4 dài nhất, nên hai thanh kia không thể kéo kết quả lệch quá 2 nhân 4.](figs/02-vi.svg)

## Vòng tròn không có ai

Nhưng bà Dunmirra đã nói "mỗi vòng một số", mà điều đó thì ta chưa chứng minh. Trị riêng nào cũng có đĩa của mình. Còn đĩa nào cũng có trị riêng chăng? Oliver đang thua, nên cậu cố tìm một tấm biển trả lời là không, và cậu tìm được:

$$\begin{pmatrix}1&-1\\2&-1\end{pmatrix}\qquad\det(tI-A)=t^2+1$$

Không số thực nào thỏa mãn $t^2+1=0$. Các trị riêng là hai số phức $i$ và $-i$. Cũng vì thế mà phải vẽ hình tròn chứ vẽ đoạn thẳng thì không đủ: số phức $a+bi$ là một điểm của mặt phẳng, đi ngang $a$, đi lên $b$, và $\lvert\lambda-a_{ii}\rvert$ là khoảng cách giữa hai điểm.

Bây giờ đến các đĩa. Đĩa thứ nhất có tâm $1$, bán kính $1$. Đĩa thứ hai có tâm $-1$, bán kính $2$. Từ $1$ đến $i$ là $\sqrt2$, dài hơn $1$. Vậy cả $i$ lẫn $-i$ đều không nằm trong đĩa thứ nhất. Đĩa này trống, còn đĩa thứ hai chứa cả hai.

![Hình 3. Hai đĩa chồng lên nhau một phần. Cả hai trị riêng nằm trong đĩa lớn, đĩa nhỏ thì trống.](figs/03-vi.svg)

Đến lượt trọng tài phải nói rõ khi nào thì "mỗi vòng một số" là đúng. Ông bảo mọi người hình dung các số ngoài đường chéo chính được vặn lớn dần lên, như vặn ngọn đèn dầu. Lúc còn ở mức $0$ thì chỉ có đường chéo chính, các trị riêng chính là các tâm, và mỗi đĩa chỉ là một điểm. Sau đó các đĩa nở ra, còn các trị riêng bắt đầu đi. Chúng đi liền mạch, không nhảy cóc. Điều này ta tạm tin: khi các hệ số của đa thức thay đổi liên tục thì các nghiệm cũng thay đổi liên tục. Lúc nào mỗi trị riêng cũng phải nằm trong một đĩa nào đó. Nếu cho đến cuối, một đĩa vẫn tách rời mọi đĩa khác thì trị riêng của nó không ra ngoài được, vì muốn ra phải băng qua khoảng trống không có đĩa nào. Kẻ khác cũng không vào được.

![Hình 4. Các số ngoài đường chéo chính ở mức 0, ở mức một nửa và ở mức đầy đủ. Các đĩa nở ra, và mỗi trị riêng (màu cam) ở yên trong đĩa của mình.](figs/04-vi.svg)

Cả một nhóm đĩa cũng theo luật ấy: nếu $k$ đĩa gộp lại không chạm đĩa nào khác thì trong nhóm có đúng $k$ trị riêng. Còn đĩa nào trong nhóm chứa mấy số thì luật này không nói. Với tấm biển đem ra đánh cược, ba đĩa rời nhau, nên bà Dunmirra nói đúng về tấm biển này.

## Rút ngắn sợi dây

Có một sợi dây rút ngắn được mà chẳng mất gì. Đổi hàng thành cột thì tấm biển vẫn giữ nguyên các trị riêng, nên ta cũng có thể xét theo cột. Ở cột thứ nhất, bên cạnh số $10$ chỉ có $1+0$. Đĩa của nó trải từ $9$ đến $11$. Ở hai cột kia, bên cạnh số $5$ có $1+1=2$, bên cạnh số $1$ có $1+1=2$, nên hai đĩa chỉ đến $7$ và đến $3$ là hết. Đĩa của số $10$ đứng riêng, và trị riêng lớn nhất nằm ở đây.

Còn một cách nữa. Cho mặt số thứ ba đếm theo đôi, tức là cú đẩy $(x;y;z)$ được ghi thành $(x;y;w)$ với $w=\frac z2$. Hàng thứ ba vốn cho $y+z$. Đếm theo đôi thì chỉ còn một nửa, mà $z$ là $2w$, nên mặt số thứ ba bây giờ chỉ $\frac12(y+2w)=\frac12y+w$. Hàng thứ nhất vốn cho $10x+y+z$, bây giờ là $10x+y+2w$. Cỗ máy vẫn là cỗ máy ấy, các trị riêng vẫn thế, nhưng tấm biển được ghi lại thành

$$\begin{pmatrix}10&1&2\\1&5&2\\0&\frac12&1\end{pmatrix}$$

Đơn vị lớn hơn làm sợi dây của chính hàng đó ngắn lại và dây của các hàng khác dài ra. Sợi dây của hàng thứ ba chỉ còn $\frac12$. Hai sợi kia dài ra, mỗi sợi thành $3$, trải từ $7$ đến $13$ và từ $2$ đến $8$. Hai đĩa ấy chồng lên nhau, nhưng đĩa thứ ba đứng riêng. Vậy trị riêng nhỏ nhất nằm giữa $0{,}5$ và $1{,}5$.

Nhờ đó ta trả lời được một câu mà xưởng nào cũng cần hỏi: tấm biển có nghịch đảo không? Nó không có nghịch đảo đúng khi nó đưa một cú đẩy khác vector 0 về vector 0, tức là khi $0$ là một trị riêng. Ở hình vẽ đầu tiên, số $0$ nằm ngay trên mép một vòng tròn nên chưa kết luận được. Bây giờ nó ở ngoài mọi đĩa, vậy nghịch đảo tồn tại. Nếu ở hàng nào số trên đường chéo chính cũng có cỡ lớn hơn tổng cỡ của các số còn lại thì $0$ luôn ở ngoài. Tấm biển như vậy gọi là **chéo trội nghiêm ngặt**, và nó khả nghịch.

![Hình 5. Các đĩa sau khi đổi đơn vị. Hai đĩa to ra, đĩa thứ ba nhỏ lại, và số 0 ở ngoài tất cả.](figs/05-vi.svg)

Với ba hàng thì đây là trò chơi. Nhưng hãy lấy một nghìn căn phòng xếp thành dãy. Mỗi mặt số chỉ ba lần cú đẩy của phòng mình, trừ đi cú đẩy của các phòng kề bên. Trên đường chéo chính toàn số $3$, cạnh nó là $-1$ cho mỗi phòng kề bên, chỗ khác là $0$. Chẳng ai muốn viết ra một đa thức bậc $1000$. Thế mà mọi đĩa đều có tâm $3$ và bán kính nhiều nhất là $2$, nên không trị riêng nào cách số $3$ quá $2$, và tấm biển khả nghịch.

## Hạt bụi

Cuối cùng Oliver cũng có đủ ba số: $5$, và từ phần còn lại $t^2-11t+8=0$ là hai số chừng $0{,}78$ và $10{,}22$. Trọng tài xử cho bà Dunmirra được chiếc bánh. Nhưng chiếc bánh nằm cạnh viên phấn suốt từ nãy, giờ đã trắng xóa. Chút bụi thì nhằm nhò gì, Oliver đang đói nên bảo thế, và cậu xin ăn giúp.

Bà Dunmirra dẫn cậu đến một tấm biển nhỏ cạnh cửa. Nó là một cầu thang ba bậc. Mỗi nhịp, các con số bước xuống một bậc: từ mặt số thứ ba sang mặt số thứ hai, từ mặt số thứ hai sang mặt số thứ nhất, còn ở mặt số thứ nhất thì rơi mất. Sau ba nhịp chẳng còn gì, và cả ba trị riêng đều bằng $0$. Rồi bà thổi một hạt bụi phấn vào góc dưới bên trái, nơi trước đó là số $0$. Hạt bụi nặng một phần nghìn:

$$\begin{pmatrix}0&1&0\\0&0&1\\\frac1{1000}&0&0\end{pmatrix}$$

Các trị riêng sẽ ra sao? Ai cũng nghĩ chúng chỉ nhích đi chừng một phần nghìn. Hãy thử cú đẩy $(1;\frac1{10};\frac1{100})$. Mặt số thứ nhất và thứ hai lấy số của mặt số kế sau, mặt số thứ ba lấy một phần nghìn của mặt số thứ nhất. Câu trả lời là $(\frac1{10};\frac1{100};\frac1{1000})$, đúng bằng một phần mười của cú đẩy. Vậy bây giờ $\frac1{10}$ là một trị riêng. Hạt bụi đã xô nó đi một đoạn gấp một trăm lần cân nặng của mình.

Còn hai trị riêng kia? Trong ba nhịp, một con số đi hết cả ba mặt số và qua hạt bụi đúng một lần. Vậy ba nhịp nhân mọi cú đẩy với $\frac1{1000}$, nên trị riêng nào cũng thỏa mãn $\lambda^3=\frac1{1000}$. Đa thức đặc trưng chính là $t^3-\frac1{1000}$. Nó có ba nghiệm phức, cả ba đều có cỡ $\frac1{10}$ và đứng cách đều nhau trên một đường tròn.

![Hình 6. Trước đó cả ba trị riêng ở số 0. Một hạt bụi 0,001 đẩy chúng ra tận đường tròn bán kính 0,1. Các mũi tên chỉ đường đi. Chấm đen bé tí ở giữa to đúng bằng hạt bụi.](figs/06-vi.svg)

| Hạt bụi trong góc | Cỡ của các trị riêng | Gấp mấy lần hạt bụi |
|---:|---:|---:|
| $10^{-3}$ | $10^{-1}$ | 100 |
| $10^{-6}$ | $10^{-2}$ | 10 000 |
| $10^{-9}$ | $10^{-3}$ | 1 000 000 |

Có phải tấm biển nào cũng dễ giật mình như vậy? Nếu một tấm biển chỉ có đường chéo chính và bụi rơi lên nó, các đĩa trả lời được ngay: mỗi tâm xê dịch đúng bằng phần bụi rơi trúng nó, mỗi bán kính bằng phần bụi ở bên cạnh, và không trị riêng nào đi xa hơn tổng hàng lớn nhất của đám bụi. Bây giờ giả sử tấm biển $A$ có đủ vector riêng để dùng làm hệ tọa độ. Viết chúng thành các cột của một tấm biển $V$. Đây lại là một lần đổi đơn vị, chỉ khác là đổi cả hướng. Trong hệ tọa độ ấy, $A$ chỉ còn đường chéo chính, như trường hợp vừa xét. Đám bụi $E$ được ghi lại thành $V^{-1}EV$, và cỡ của nó nhiều nhất là $\lVert V^{-1}\rVert\,\lVert E\rVert\,\lVert V\rVert$, ở đây cặp vạch kép chỉ tổng hàng lớn nhất. Vậy mỗi trị riêng mới cách một trị riêng cũ nào đó nhiều nhất là

$$\kappa(V)\,\lVert E\rVert\qquad\text{với}\quad\kappa(V)=\lVert V\rVert\,\lVert V^{-1}\rVert$$

Đó là **định lý Bauer và Fike**. Thừa số $\kappa(V)$ là số điều kiện ở truyện 13.3, nhưng tính cho các vector riêng. Ví dụ, tấm biển có hai hàng $1$, $1$ và $0$, $1{,}1$ có hai trị riêng $1$ và $1{,}1$, ứng với hai vector riêng $(1;0)$ và $(1;\frac1{10})$. Vậy

$$V=\begin{pmatrix}1&1\\0&\frac1{10}\end{pmatrix}\qquad V^{-1}=\begin{pmatrix}1&-10\\0&10\end{pmatrix}\qquad\kappa(V)=2\cdot11=22$$

Một hạt bụi $0{,}001$ không xô được trị riêng nào đi quá $0{,}022$. Rơi vào góc dưới bên trái, nó xô cả hai đi chừng $0{,}009$. Hướng của các vector riêng càng gần trùng nhau thì $\kappa(V)$ càng lớn. Cầu thang thì không có đủ ba hướng như vậy. Mọi vector riêng của nó nằm trên một đường thẳng, không có $V$ nào cả, và định lý chẳng hứa điều gì.

## Con đường đã đi

![Hình 7. Từ một vụ đánh cược đến một hạt bụi phấn.](figs/07-vi.svg)

::: {.verse}
**Hạt bụi**

| Bụi từ viên phấn bay ra,
|     Đậu thang ba bậc, thật thà nói ngay:
| "Tôi đây nhẹ bỗng thế này,
|     Một phần nghìn nhỏ, chẳng lay nổi gì."
|
| Gõ thang, nghe tiếng thầm thì:
|     Mới rồi ba nhịp còn gì nữa đâu.
| Bây giờ ba nhịp theo nhau,
|     Còn phần nghìn tiếng lúc đầu vẫn ngân.
:::

Oliver nhìn chiếc bánh trắng xóa và quyết định là mình không đói. Alice thì nghĩ đến một nghìn căn phòng. Phải có người quét bụi ở đó, mà chẳng ai quét được sạch hoàn toàn. Có loại tấm biển nào mà bụi không thể xô các trị riêng đi xa hơn cân nặng của chính hạt bụi không?

## Bí mật toán học

> **Gershgorin.** Cho $A$ là ma trận phức cỡ $n\times n$ và $R_i=\sum_{j\ne i}\lvert a_{ij}\rvert$. Mỗi trị riêng nằm trong ít nhất một trong các đĩa $\lvert z-a_{ii}\rvert\le R_i$.
>
> **Đếm.** Nếu $k$ đĩa gộp lại không gặp đĩa nào trong $n-k$ đĩa còn lại thì chúng chứa đúng $k$ trị riêng, kể cả bội.
>
> **Chéo trội.** Nếu $\lvert a_{ii}\rvert>R_i$ với mọi $i$ thì $A$ khả nghịch.
>
> **Bauer và Fike.** Cho $A=V\Lambda V^{-1}$ với $\Lambda$ là ma trận đường chéo. Với mỗi trị riêng $\mu$ của $A+E$ có một trị riêng $\lambda$ của $A$ sao cho $\lvert\mu-\lambda\rvert\le\kappa(V)\lVert E\rVert$.
>
> **Cầu thang.** Với khối Jordan cỡ $n$ của số $0$, nếu đặt $\varepsilon\ne0$ vào góc dưới bên trái thì cả $n$ trị riêng đều có cỡ $\lvert\varepsilon\rvert^{1/n}$.

Cách đọc các ký hiệu: $a_{ij}$ là số ở hàng $i$, cột $j$, và $\sum_{j\ne i}$ là cộng qua mọi chỗ trong hàng trừ chỗ trên đường chéo chính. Đĩa là đường tròn kể cả phần bên trong. Kể cả bội nghĩa là nghiệm kép của đa thức đặc trưng được đếm là hai. $\Lambda$ có các trị riêng trên đường chéo chính và $0$ ở chỗ khác. Cỡ trong định lý Bauer và Fike là tổng hàng lớn nhất, như trong truyện. Cũng có thể dùng tổng cột lớn nhất, hoặc chuẩn ứng với độ dài.

Các đĩa cũng dùng được theo cột, vì $A$ và ma trận chuyển vị của nó có cùng đa thức đặc trưng. Ma trận thực có thể có trị riêng phức, và chúng cũng nằm trong các đĩa.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Đĩa Gershgorin | Ngón tay trên đường chéo chính, sợi dây dài bằng phần còn lại | Biết trị riêng nằm đâu mà không cần đa thức |
| Chứng minh | Giọng to nhất trong cú đẩy | Hiểu vì sao không trị riêng nào thoát được |
| Đĩa đứng riêng | Hòn đảo không ai ra được | Đếm trị riêng |
| Chéo trội | Số 0 ở bên ngoài | Biết chắc có nghịch đảo |
| Bụi trên cầu thang | Một phần nghìn thành một phần mười | Dè chừng khi trị riêng trùng nhau mà thiếu vector riêng |
| Bauer và Fike | Số điều kiện của các vector riêng | Biết bụi có thể xô trị riêng đi bao xa |

## Thử nghĩ xem

1. Hãy vẽ các đĩa của tấm biển có ba hàng $4$, $1$, $0$ và $1$, $0$, $1$ và $0$, $1$, $-4$. Mỗi đĩa chứa mấy trị riêng?
2. Tấm biển có ba hàng $3$, $1$, $1$ và $1$, $-4$, $2$ và $0$, $1$, $2$ có khả nghịch không? Đừng tính định thức.
3. Cầu thang hai bậc có hai hàng $0$, $1$ và $0$, $0$. Các trị riêng là bao nhiêu nếu $\frac1{10\,000}$ rơi vào góc dưới bên trái?

::: {.answers}
**Lời giải.** 1. Các tâm là $4$, $0$, $-4$, các bán kính là $1$, $2$, $1$. Ba đĩa trải từ $3$ đến $5$, từ $-2$ đến $2$ và từ $-5$ đến $-3$. Chúng rời nhau, nên mỗi đĩa chứa một trị riêng. 2. Có. Phần còn lại của ba hàng là $2$, $3$ và $1$, còn các số trên đường chéo chính có cỡ $3$, $4$ và $2$. Hàng nào đường chéo chính cũng thắng, nên $0$ ở ngoài mọi đĩa. 3. Hai nhịp nhân mọi cú đẩy với $\frac1{10\,000}$, nên $\lambda^2=\frac1{10\,000}$, và các trị riêng là $\frac1{100}$ và $-\frac1{100}$.
:::

## Ghi chú lịch sử

**Những vòng tròn bằng tiếng Đức.** Semyon Gershgorin làm việc ở Leningrad, nghiên cứu tính đàn hồi, dao động và các cơ cấu máy. Các bài báo năm 1925 và 1926 của ông viết bằng tiếng Nga, nhưng bài về những vòng tròn thì ra năm 1931 bằng tiếng Đức, nhan đề "Über die Abgrenzung der Eigenwerte einer Matrix". Ludwig Elsner đoán rằng đó là một trong những lý do khiến Olga Taussky-Todd và Alfred Brauer đọc nó và làm cho phương Tây biết đến nó trong những năm 1940. Gershgorin không được thấy điều ấy. Ông mất năm 1933, khi mới 31 tuổi.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Semyon Aranovich Gershgorin", MacTutor History of Mathematics, Đại học St Andrews.*

**Những thanh nối biết nhân.** Gershgorin còn gặp số phức cả trong xưởng máy. Trong một bài báo năm 1926, ông mô tả các cơ cấu gồm nhiều thanh nối với nhau, có thể cộng, trừ, nhân, chia số phức. Có cơ cấu tính bình phương, có cơ cấu tính lập phương, và chúng cũng có thể dùng để khai căn bậc hai, bậc ba.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Semyon Aranovich Gershgorin", MacTutor History of Mathematics, Đại học St Andrews.*
