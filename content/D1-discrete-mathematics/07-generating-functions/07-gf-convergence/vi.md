---
title: Có được thay số vào không?
form: 2
quote: "Sợi dây vẫn khỏe mạnh, cho tới khi có người hỏi nó một con số."
by: "Sổ khiếu nại của nhà giặt, dòng cuối cùng"
---

Cái tay quay được tháo từ một máy cán đồ cũ, và Oliver đã bắt vít nó vào cột bên cửa sổ.

Hôm ấy là thứ Bảy, và cậu nhất định cộng cả sợi dây một lần cho xong. Ai quay tay quay là chọn một số $x$. Khi ấy tấm thẻ ở kẹp số $n$, có ghi số $a_n$, cân nặng $a_nx^n$. Một cái cân bên cửa sổ cho biết cả sợi dây nặng bao nhiêu. Trọng lượng âm thì kéo lên trên, như một quả bóng bay.

![Hình 1. Tay quay đặt x bằng một phần hai. Các thẻ của dây toàn số một đều ghi số 1, nhưng chúng không nặng bằng nhau.](figs/01-vi.svg)

Bà thợ giặt lắc đầu. Cả tuần nay $x^n$ là tên của một cái kẹp, có ai hỏi $x$ bằng bao nhiêu đâu. "Bà có cần cộng đâu ạ," Oliver nói. "Trên nhãn có sẵn rồi." Dây toàn số một có nhãn $\frac1{1-x}$. Vậy dù đặt số nào, cái cân cũng phải chỉ giá trị của nhãn. Có đúng thế không?

## Trước là một phần hai, sau là hai

Đầu tiên cậu đặt $x=\frac12$. Nhãn bảo $\frac1{1-\frac12}=2$. Các thẻ nặng $1,\frac12,\frac14,\frac18,\dots$, và Alice ghi lại các tổng dồn: $1$, rồi $1\frac12$, rồi $1\frac34$, rồi $1\frac78$. Phần còn thiếu để đủ $2$ lúc nào cũng đúng bằng trọng lượng của tấm thẻ cuối. Vậy các tổng tiến gần $2$ bao nhiêu cũng được mà không bao giờ vượt qua. Cái nhãn nói đúng.

![Hình 2. Các trọng lượng khi x = 1/2, hết thẻ này đến thẻ khác. Mỗi thẻ lấp một nửa khoảng còn trống.](figs/02-vi.svg)

Rồi cậu đặt $x=2$. Nhãn bảo $\frac1{1-2}=-1$. Vậy sợi dây sẽ kéo lên trên, và Oliver ôm chặt lấy cái cột. Nhưng các thẻ nặng $1,2,4,8,16,\dots$ Sợi dây kêu răng rắc, chìm xuống kênh rồi đứt. Họ phải vớt thẻ suốt một tiếng đồng hồ.

| Cộng thẻ tới kẹp số | 0 | 1 | 2 | 3 | 4 | Nhãn |
|---|---:|---:|---:|---:|---:|---:|
| $x=\frac12$ | $1$ | $1{,}5$ | $1{,}75$ | $1{,}875$ | $1{,}9375$ | $2$ |
| $x=-1$ | $1$ | $0$ | $1$ | $0$ | $1$ | $\frac12$ |
| $x=2$ | $1$ | $3$ | $7$ | $15$ | $31$ | $-1$ |

Sai ở đâu? Nếu lấy các thẻ đến kẹp số $n$ rồi nhân với $1-x$ thì mọi thứ triệt tiêu, chỉ còn hai số hạng, và ta có

$$1+x+x^2+\cdots+x^n=\frac{1-x^{n+1}}{1-x}.$$

Điều này đúng với mọi số khác $1$. (Với $x=1$ thì thẻ nào cũng nặng $1$, và các tổng dồn $1,2,3,4,\dots$ lớn mãi.) Nhưng trên nhãn không có $x^{n+1}$. Chỉ được bỏ nó đi nếu càng ra xa nó càng tiến về $0$, và điều đó xảy ra khi $-1<x<1$, ngoài ra không với số nào khác. Với $x=2$, chính phần bị bỏ đi ấy làm chìm sợi dây. Với $x=-1$, nó nhảy qua nhảy lại giữa $1$ và $-1$, và cái cân không bao giờ đứng yên.

Vậy ta nói: sợi dây **chịu được** số $x$ nếu các tổng dồn của nó tiến tới một con số. Con số ấy là giá trị của dây tại $x$. Nếu không, sợi dây **đứt** ở đó. Sách toán nói rằng dây *hội tụ* trong trường hợp đầu và *phân kỳ* trong trường hợp sau.

![Hình 3. Các tổng dồn khi x = −1 và khi x = 2. Trong cả hai trường hợp chúng không tiến tới một con số nào.](figs/03-vi.svg)

::: {.verse}
**Cái tay quay**

| Quay về một nửa, dây êm,
| Thẻ sau nhẹ nửa, cân thêm ít dần.
| Số hai trước mặt, thật gần,
| Cộng bao nhiêu thẻ vẫn cần chút thôi.
| Quay hai, nhãn bảo: "Xong rồi,
| Cân ra trừ một!" Ai ngồi tin đâu.
| Dây rung, nặng trĩu, chìm sâu,
| Đứt tung, thẻ trắng một màu khắp kênh.
:::

## Quay được bao xa

Vậy dây nào cũng đứt ở $1$, Oliver ghi vào sổ khiếu nại. Alice treo dây của người lát đường lên, $1,1,2,3,5,8,13,\dots$ với nhãn $\frac1{1-x-x^2}$, rồi quay từ từ. Ở $x=\frac1{10}$, cái cân chỉ

$$1+0{,}1+0{,}02+0{,}003+0{,}0005+\cdots=\frac{100}{89}=1{,}1235955\ldots$$

Có thể đọc thấy mấy tấm thẻ đầu ngay trong các chữ số. Nhưng dây này đứt từ lâu trước khi đến $1$.

Điều quyết định là trọng lượng thay đổi thế nào từ kẹp này sang kẹp sau. Trọng lượng ở kẹp số $n+1$ bằng trọng lượng ở kẹp số $n$ nhân với $\frac{a_{n+1}}{a_n}\cdot x$. Giả sử càng ra xa, các thương $\frac{a_{n+1}}{a_n}$ càng tiến tới một số $L$. Khi ấy ở ngoài xa, mỗi thẻ nặng gần bằng $Lx$ lần thẻ đứng trước. Nếu $Lx$ nằm giữa $-1$ và $1$ thì sợi dây cũng giống dây toàn số một lúc quay ít, và nó chịu được. Nếu $Lx$ lớn hơn $1$ hoặc nhỏ hơn $-1$ thì độ lớn của các trọng lượng cứ tăng, và nó đứt. Vậy chỉ cần độ lớn của $L$, không cần dấu, và ranh giới là ở $|x|=\frac1{|L|}$.

Với người lát đường, các thương là $1;\ 2;\ 1{,}5;\ 1{,}667;\ 1{,}6;\ 1{,}625$, và như đã thấy hôm thứ Ba, chúng tiến tới tỉ số vàng $1{,}618\ldots$ Vậy dây của ông chịu được cho đến $\frac1{1{,}618\ldots}=0{,}618\ldots$

Dây nào cũng có một ranh giới $R$ như thế, dù các thương chẳng tiến tới đâu cả. Lấy các thẻ $1,2,1,2,1,2,\dots$ Các thương của chúng nhảy qua nhảy lại giữa $2$ và $\frac12$. Tại $x=1$, không thẻ nào nặng hơn $2$. Vậy tại $x=\frac12$, tấm thẻ ở kẹp số $n$ nặng nhiều nhất là $2\cdot\left(\frac12\right)^n$. Đó là gấp đôi thẻ của dây toàn số một, mà dây ấy chịu được số $\frac12$. Vậy dây này cũng chịu được.

Với dây nào cũng làm được như thế. Giả sử tại một số $r>0$ nào đó, không trọng lượng nào có độ lớn vượt quá một số cố định $K$. Bây giờ ta quay lùi về một số $x$ gần $0$ hơn. Ở đó, trọng lượng của tấm thẻ ở kẹp số $n$ có độ lớn nhiều nhất là $K\cdot q^n$ với $q=\frac{|x|}r$, và $q$ nhỏ hơn $1$. Vậy sợi dây chịu được mọi số $x$ như thế. Ranh giới $R$ gọi là **bán kính hội tụ**: dây chịu được mọi $x$ mà $|x|<R$, và đứt ở mọi $x$ mà $|x|>R$. Còn ngay tại $R$ và $-R$ thì không có quy tắc chung.

| Sợi dây | Các thẻ | Thương tiến tới | Ranh giới $R$ |
|---|---|---:|---:|
| Dây toàn số một | $1,1,1,1,1$ | $1$ | $1$ |
| Lũy thừa của hai | $1,2,4,8,16$ | $2$ | $\frac12$ |
| Lối đi của người lát đường | $1,1,2,3,5$ | $1{,}618\ldots$ | $0{,}618\ldots$ |
| Áo lồng trong áo | $1,1,2,5,14$ | $4$ | $\frac14$ |
| Một cái giỏ, $E$ | $1,1,\frac12,\frac16,\frac1{24}$ | $0$ | không có |
| Mọi thứ tự, không chia | $1,1,2,6,24$ | lớn mãi | $0$ |

![Hình 4. Mỗi dây chịu được những số nào. Với E thì không có ranh giới, còn dây có các thẻ n! chỉ chịu được số 0. Các vòng tròn rỗng không nói gì về chính hai đầu mút.](figs/04-vi.svg)

## Ranh giới nằm trên nhãn

Bây giờ hãy nhìn nhãn của người lát đường. Mẫu của nó là $1-x-x^2$, và mẫu này bằng $0$ tại $x=0{,}618\ldots$ Ở đó cái nhãn không có giá trị, và ranh giới của dây nằm đúng ở đó. Với phân thức nào cũng thế: ranh giới cách $0$ đúng bằng nghiệm gần $0$ nhất của mẫu, sau khi đã rút gọn hết. Muốn chứng minh thì phải biết nhiều giải tích hơn, nên ở đây ta tạm tin quy tắc này.

Có một ví dụ trông như ngoại lệ. Dây $1-x^2+x^4-\cdots$ của $\frac1{1+x^2}$ đứt ở $1$, dù trên trục số $1+x^2$ không bao giờ bằng $0$. Nhưng còn có các số phức, chúng lấp đầy cả một mặt phẳng. Một trong số đó là $i$, với $i\cdot i=-1$. Vậy $1+x^2$ bằng $0$ tại $i$ và tại $-i$, và cả hai đều cách $0$ một khoảng bằng $1$.

![Hình 5. Nhãn của người lát đường vẽ thành đường cong, cùng các tổng dồn đến kẹp số 3 và đến kẹp số 8. Ở 0,618 đường cong đi lên mãi.](figs/05-vi.svg)

Điều này có ích cho ai muốn biết một số đếm lớn nhanh thế nào. Hãy tìm nghiệm gần nhất, gọi khoảng cách của nó đến $0$ là $R$. Ở ngoài xa, từ kẹp này sang kẹp sau các thẻ lớn lên gần đúng $\frac1R$ lần, nếu các thương có tiến tới một con số.

## Bên trong ranh giới

Ở bên trong ranh giới, sợi dây là một hàm số, và tổng với tích của các dây là tổng với tích của các giá trị. Hơn nữa, nếu hai dây có cùng giá trị ở gần $0$ thì ở mỗi kẹp chúng có cùng tấm thẻ. Hai điều này thuộc về giải tích, và ở đây ta dùng mà không chứng minh.

Chúng có ích ngay. Hôm thứ Tư ta phải giải $C=1+xC^2$ để tìm dây của các số Catalan. Với một số $x$, đây là phương trình bậc hai, và nó có hai nghiệm, một nghiệm có dấu cộng và một nghiệm có dấu trừ trước căn. Tại $x=0{,}1$, hai nghiệm ấy là $8{,}873$ và $1{,}127$. Cái cân chỉ $1+0{,}1+0{,}02+0{,}005+0{,}0014+\cdots$, và tổng này tiến tới $1{,}127$. Vậy dấu trừ là đúng. Ở gần $0$, sợi dây chỉ nặng hơn tấm thẻ ở kẹp số $0$ của nó một chút, còn nghiệm kia thì lớn vô hạn.

![Hình 6. Hai nghiệm của C = 1 + xCC với x đến 1/4. Các chấm là số mà cái cân chỉ, với năm số x.](figs/06-vi.svg)

Còn hai phép tính nhỏ nữa. Tung một đồng xu cân đối cho đến khi ra mặt ngửa. Khả năng chỉ cần một lần tung là $\frac12$, hai lần là $\frac14$, ba lần là $\frac18$. Cứ $1000$ lượt chơi thì khoảng $500$ lượt tung một lần, $250$ lượt tung hai lần, $125$ lượt tung ba lần. Vậy số lần tung trung bình là $1\cdot\frac12+2\cdot\frac14+3\cdot\frac18+\cdots$ Đó là dây $x+2x^2+3x^3+\cdots=\frac x{(1-x)^2}$ tại $x=\frac12$, và nhãn của nó cho $\frac12:\frac14=2$. Vì $\frac12$ nằm bên trong ranh giới $1$ nên ta tin được cái nhãn.

Thế còn những cái móc hôm thứ Sáu? Tỉ lệ các thứ tự mà không chiếc áo nào ở đúng móc của nó là tổng dồn của $1,-1,\frac12,-\frac16,\dots$ Đó là các trọng lượng của $E$ tại $x=-1$. $E$ không có ranh giới, nên các tổng tiến tới một con số, là $E(-1)$. Giá trị $E(1)=1+1+\frac12+\frac16+\cdots=2{,}71828\ldots$ được gọi là $e$, và $E(1)\cdot E(-1)=1$. Vậy tỉ lệ ấy tiến tới

$$E(-1)=\frac1e=0{,}36788\ldots$$

Nó không bao giờ tới nơi. Các thẻ đổi dấu và nhỏ dần, nên tổng nào cũng nhảy qua đích: với $4$ chiếc áo thì hơi cao quá, với $5$ chiếc thì hơi thấp quá.

![Hình 7. Tỉ lệ với 0 đến 7 chiếc áo. Lần nào nó cũng nhảy qua 1/e, và mỗi lần nhảy một ngắn hơn.](figs/07-vi.svg)

## Con đường đã đi

![Hình 8. Từ cái tay quay đến những cái móc.](figs/08-vi.svg)

Còn lại sợi dây của mọi thứ tự, $1+x+2x^2+6x^3+24x^4+\cdots$ Nó đứt ở mọi số khác $0$. Tại $x=\frac1{10}$, các trọng lượng lúc đầu nhỏ dần, nhưng từ kẹp số $10$ trở đi thì chúng lớn mãi. Oliver muốn vứt sợi dây này đi. Bà thợ giặt treo nó lên lại, không có tay quay. Vẫn cộng được, nhân được, và chia cho nó cũng được: nghịch đảo của nó bắt đầu bằng $1,-1,-1,-3,-13$. Làm những việc ấy thì chẳng ai cần biết $x$ bằng bao nhiêu. Rồi bà tháo cái tay quay ra, trả nó về máy cán đồ.

::: {.verse}
**Tên hay số**

| Khi x chỉ là tên,
| Dây nào treo cũng được.
| Thay số vào chữ x,
| Phải hỏi ranh giới trước.
|
| Chưa tới đó: dây yên.
| Vượt qua là đứt tung.
| Còn ngay trên ranh giới,
| Chẳng có luật nào chung.
|
| Dây đứt ở chỗ nào,
| Xem nghiệm nào gần nhất.
| Thẻ ngoài xa lớn sao,
| Nghiệm ấy cũng nói thật.
:::

Chủ nhật không ai giặt giũ gì. Gác phơi bỏ trống, trên đó có mấy dải giấy, mấy đồng xu và hai con xúc xắc. Ở đó, tự tay ta tìm ra được những gì?

## Bí mật toán học

> **Bán kính hội tụ:** với mỗi dây $\displaystyle\sum_{n\ge0}a_nx^n$ có một ranh giới $R$, là một số $\ge0$ hoặc $\infty$. Tổng có giá trị với mọi $x$ mà $|x|<R$, và không có giá trị với mọi $x$ mà $|x|>R$. Khi $|x|=R$ thì phải xét từng dây.
>
> **Các thương:** nếu $\left|\dfrac{a_{n+1}}{a_n}\right|$ tiến tới $L$ thì $R=\dfrac1L$. Với $L=0$ thì $R=\infty$, còn nếu các thương lớn lên vô hạn thì $R=0$.
>
> **Phân thức:** với một thương của hai đa thức không có nhân tử chung, mẫu khác $0$ tại $x=0$, thì $R$ là khoảng cách từ $0$ đến nghiệm gần nhất của mẫu. Nghiệm phức cũng được tính. (Ở đây ta tạm tin điều này.)
>
> **Bên trong ranh giới**, giá trị của tổng hoặc tích các dây là tổng hoặc tích các giá trị. Hai dây có cùng giá trị ở gần $0$ thì có cùng các tấm thẻ.
>
> **Ví dụ:** $\dfrac1{1-x}$ chịu được mọi $x$ mà $|x|<1$. $E(x)=\displaystyle\sum_{n\ge0}\frac{x^n}{n!}$ chịu được mọi $x$, $E(1)=e$, và $\dfrac{W_n}{n!}$ tiến tới $\dfrac1e$.

$|x|$ là khoảng cách từ $x$ đến $0$, còn $\infty$ ở chỗ của $R$ nghĩa là không có ranh giới. "Có giá trị" nghĩa là các tổng dồn tiến tới một con số.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Thay số vào | Một tay quay và một cái cân | Biến sợi dây thành hàm số |
| Bán kính $R$ | Quay được bao xa | Biết lúc nào nhãn nói thật |
| Các thương | So mỗi thẻ với thẻ đứng trước | Tìm $R$ từ các thẻ |
| Nghiệm gần nhất | Đường cong đi lên mãi | Tìm $R$ từ nhãn, và biết thẻ lớn nhanh thế nào |
| $R=0$ | Sợi dây không có tay quay | Thấy rằng dây không cần số |
| $\frac1e$ | Một tỉ lệ cứ nhảy qua đích | Nhiều áo, không chiếc nào đúng móc |

## Thử nghĩ xem

1. Dây có các thẻ $1,3,9,27,\dots$ mang nhãn $\frac1{1-3x}$. $R$ của nó bằng bao nhiêu, và cái cân chỉ gì tại $x=\frac16$, tại $x=\frac12$?
2. Dây của $\frac1{(1-2x)(1-3x)}$ chịu được đến đâu, và ở ngoài xa mỗi thẻ gấp mấy lần thẻ đứng trước?
3. Với $7$ chiếc áo, tỉ lệ các thứ tự không có chiếc nào đúng móc cao hơn hay thấp hơn $\frac1e$?

::: {.answers}
**Lời giải.** 1. $R=\frac13$. Tại $\frac16$ nhãn cho $\frac1{1-\frac12}=2$, và điều này đúng. Tại $\frac12$ nhãn cho $-2$, nhưng dây đứt, vì các trọng lượng $1,\frac32,\frac94,\dots$ lớn dần. 2. Các nghiệm của mẫu là $\frac12$ và $\frac13$. Nghiệm gần nhất là $\frac13$, nên $R=\frac13$, và mỗi thẻ gần bằng $3$ lần thẻ đứng trước. 3. Thấp hơn. Tấm thẻ cuối, $-\frac1{7!}$, có dấu trừ, nên tổng vừa nhảy xuống dưới đích, giống như với $1$, $3$ và $5$ chiếc áo.
:::

## Ghi chú lịch sử

**Thế giới từ hư không.** Guido Grandi là một tu sĩ và là giáo sư ở Pisa. Trong một cuốn sách in năm $1703$, ông thay $x=1$ vào $\frac1{1+x}=1-x+x^2-x^3+\cdots$ Bên trái ông được $\frac12$. Bên phải ông được $1-1+1-1+\cdots$, và nếu gộp từng đôi số hạng thì đó là $0+0+0+\cdots$ Trong bản thảo đầu tiên, ông viết rằng điều này chứng tỏ Chúa có thể tạo ra thế giới từ hư không. Người kiểm duyệt cho in phần toán, nhưng lời nhận xét ấy thì phải bỏ. Đến lần in thứ hai, năm $1710$, Grandi được phép in nó.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Luigi Guido Grandi", MacTutor History of Mathematics.*
