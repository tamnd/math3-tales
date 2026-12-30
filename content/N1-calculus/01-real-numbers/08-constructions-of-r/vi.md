---
title: Hai thợ bện, một sợi dây
form: 2
quote: "Sợi dây của ông nhà tôi giống hệt sợi của tôi. Tôi không ưa nó chính là vì thế."
by: "Người thợ bện ở xưởng bên trái"
---

Từ hôm thứ Ba, quân xe trắng là một cái cối xay tiêu. Quân xe thật đã rơi xuống sông trong một pha tấn công nóng vội, mà giáo sư Abel và bà Fenoth, người lái đò, thì vẫn phải chơi tiếp bằng cách nào đó. "Đấy đâu phải quân xe," Oliver nói. Bà Fenoth đẩy cái cối xay tiêu đi thẳng năm ô và ăn một quân tượng. Bà bảo nó đi như xe, ăn như xe, và cũng bị ăn như xe. Còn đòi gì ở một quân xe nữa?

Thư từ để bên cạnh bàn cờ. Oliver đã viết cho xưởng bện dây, hỏi họ lấy gì mà làm ra các chỗ trên sợi dây, tất cả các chỗ, kể cả những chỗ không có phân số nào. Có hai lá thư trả lời. Hai người thợ bện là vợ chồng, và họ làm ở hai xưởng riêng, vì đúng chuyện này mà họ không nhất trí được với nhau. Người nào cũng viết rằng chỗ của người kia chẳng phải là chỗ.

Ai đúng đây?

![Hình 1. Bàn cờ vào buổi tối cuối cùng. Cái cối xay tiêu đứng ở chỗ quân xe và đi như quân xe.](figs/01-vi.svg)

## Xưởng bên trái: một đống là một chỗ

Cả hai chỉ có một thứ sợi, đó là các phân số. Với phân số thì họ thạo. Bà thợ ở xưởng bên trái viết thế này: "Ở cánh cổng không có phân số, nên tôi không cầm vào đấy được. Nhưng phân số nào thì tôi cũng nói được là nó có ở trước cổng hay không. Tôi quét hết những phân số ở trước cổng thành một đống. Đống ấy chính là chỗ đó."

Bình phương của chỗ cánh cổng là $2$, nên đống của bà gồm mọi phân số $q$ có $q\le0$ hoặc $q^2<2$. Trong đống có $-5$, $1$, $1{,}4$ và $1{,}41$. Không có $1{,}5$ và $1{,}42$. Lời mô tả này không nhắc gì đến $\sqrt2$, vậy mà ngoài chỗ ấy ra không chỗ nào có đúng những phân số này ở đằng trước.

"Đống thì đâu phải là chỗ," Oliver nói. "Chỗ thì phải nằm *ở đó*." Cậu nhìn cái cối xay tiêu và im lặng một lúc.

Không phải đống gì cũng được. Trên cửa xưởng bên trái có đóng ba quy tắc:

1. Đống không rỗng, và cũng không phải là tất cả các phân số.
2. Đã có một phân số trong đống thì mọi phân số đứng trước nó cũng ở trong đống.
3. Đống không có phân số cuối cùng.

Một đống như thế gọi là một **lát cắt Dedekind**, vì nó cắt các phân số làm hai: những phân số ở trước và phần còn lại. Quy tắc thứ ba trông như một ý thích trái khoáy. Hãy xét chỗ $1$. Có thể quét mọi phân số ở trước $1$, mà cũng có thể quét thêm cả số $1$. Thế thì một chỗ có hai đống, và người khách ở đó nhận hai tờ hóa đơn. Quy tắc ấy bỏ đống thứ hai đi.

| Đống | Có phải lát cắt không? | Chỗ của nó |
|---|---|---|
| mọi $q<1$ | phải | $1$ |
| mọi $q\le1$ | không, $1$ là phân số cuối cùng | |
| chỉ có $\frac12$ và $\frac34$ | không, thiếu những phân số đứng trước | |
| mọi $q\le0$, và mọi $q$ có $q^2<2$ | phải | $\sqrt2$ |

![Hình 2. Hai lát cắt. Ở trên, phần còn lại bắt đầu bằng phân số 1. Ở dưới, phần còn lại không có phân số đầu tiên.](figs/02-vi.svg)

## Đống thì làm việc được không?

Quân xe không đi được thì chỉ là một mẩu gỗ. Vậy các đống cũng phải trổ tài xem sao.

*Chỗ nào đứng trước?* Chỗ có đống nằm gọn trong đống kia. Cái gì ở trước $1$ thì cũng ở trước $\sqrt2$, còn $1{,}2$ thì chỉ có trong đống thứ hai.

*Tổng là gì?* Lấy từng phân số của đống thứ nhất cộng với từng phân số của đống thứ hai. Ta thử với đống của $\frac12$ và đống của $\frac13$. Một phân số bé hơn $\frac12$ cộng với một phân số bé hơn $\frac13$ thì được tổng bé hơn $\frac56$. Và mọi phân số bé hơn $\frac56$ đều xuất hiện. Chẳng hạn $0{,}8$ còn thiếu $\frac1{30}$. Ta bớt ở mỗi bên một nửa chỗ thiếu ấy: $\frac{29}{60}+\frac{19}{60}=0{,}8$. Vậy tổng là đống của $\frac56$, đúng như phải thế.

Nhưng câu hỏi lớn là quy tắc thứ mười hai, tiên đề về tính đầy đủ. Quy tắc ấy đòi: nếu cho một số chỗ, ít nhất là một, và có một chỗ mà không chỗ nào trong đó vượt qua, thì phải có chỗ đầu tiên như thế. Cho đến nay ta mới chỉ có điều này trên tấm bảng, và phải tin rằng ở đâu đó có một sợi dây giữ đúng quy tắc. Nếu các chỗ là những cái đống thì tìm chỗ đầu tiên không ai vượt qua bằng cách nào?

Đổ hết chúng vào một đống.

![Hình 3. Đống trước nằm trong đống sau. Đổ tất cả vào một chỗ thì được chỗ đầu tiên mà không chỗ nào vượt qua.](figs/03-vi.svg)

Ta kiểm tra lại xem. Đống lớn có phải lát cắt không? Nó không rỗng. Nó không phải là tất cả, vì mọi đống đều nằm trong đống của cái chỗ không ai vượt qua. Có phân số nào thì có mọi phân số đứng trước. Và nó không có phân số cuối cùng: phân số nào trong đó cũng đến từ một đống đã cho, mà trong đống ấy có sẵn một phân số ở xa hơn. Vậy đống lớn là một chỗ. Không chỗ nào đã cho vượt qua nó, vì đống của chúng nằm cả trong đó. Thế nó có phải là chỗ *đầu tiên* như vậy không? Một chỗ không ai vượt qua thì có đống chứa mọi đống đã cho. Thế thì đống của nó chứa cả đống lớn, nên nó không thể đứng trước.

Xong. Điều mà với sợi dây cũ người ta phải đòi hỏi, thì ở xưởng bên trái chỉ là kết quả của việc dọn dẹp. Oliver đếm số dòng. Cậu tưởng phải dài hơn.

::: {.verse}
**Cối xay tiêu**

| Xe rơi xuống nước mất rồi,
| Cối xay tiêu được ra ngồi thế chân.
| Đi ngang đi dọc chuyên cần,
| Ăn luôn quân tượng đứng gần bên sông.
| Vua kia mặt mũi trắng bong,
| Hậu ho mấy tiếng, tốt trong lệ nhòa.
| Hắt hơi một cái, thế là
| "Chiếu!" bà Fenoth hô ra giữa bàn.
| Thắng rồi, cối đứng hiên ngang,
| Xin từ nay khỏi vào hàng muối tiêu.
:::

## Xưởng bên phải: một dãy là một chỗ

"Nhà tôi," ông thợ ở xưởng bên phải viết, "quét nhà rồi gọi đó là dây. Còn tôi thì đi." Ông đưa ra một dãy phân số khép lại dần quanh cánh cổng: $1$, $1{,}4$, $1{,}41$, $1{,}414$ và tiếp tục như thế, mỗi lần thêm một chữ số.

Ông không thể nói rằng chúng đến gần cánh cổng, vì ở đó không có phân số, mà ông thì chưa có gì khác. Thế là ông nói mà không nhắc đến cánh cổng: chúng đến gần *nhau*. Bạn cứ cho một khoảng cách, chẳng hạn $0{,}01$. Từ $1{,}41$ trở đi, hai số hạng bất kỳ của dãy cách nhau chưa tới chừng ấy. Bạn cho khoảng cách bé hơn thì chỉ việc bắt đầu muộn hơn. Một dãy như thế gọi là **dãy Cauchy**.

Có điều nhiều người cùng đi về một cánh cổng.

| Số hạng | Từ phía dưới | Từ phía trên | Hiệu |
|---:|---:|---:|---:|
| 1 | 1 | 2 | 1 |
| 2 | 1,4 | 1,5 | 0,1 |
| 3 | 1,41 | 1,42 | 0,01 |
| 4 | 1,414 | 1,415 | 0,001 |

![Hình 4. Hai dãy phân số thuộc về cùng một chỗ. Hiệu của chúng giảm về 0.](figs/04-vi.svg)

Nếu mỗi dãy là một chỗ thì một người khách lại nhận hai tờ hóa đơn. Vì vậy ông thợ buộc các dãy lại thành bó. Hai dãy thuộc cùng một bó nếu hiệu của chúng dần về $0$, nghĩa là bạn cho khoảng cách nào thì rốt cuộc hiệu ấy cũng xuống dưới và ở lại dưới đó. Một chỗ là cả một bó. Muốn cộng hai chỗ, ta lấy ở mỗi bó một dãy rồi cộng từng số hạng. Lấy dãy nào trong bó cũng được.

Cách này phải sắp xếp lâu hơn. Ở đây rốt cuộc cũng có được quy tắc thứ mười hai, nhưng phải đổ mồ hôi. Bù lại, cách này dùng được ở bất cứ đâu có thể nói hai thứ cách nhau bao xa, kể cả khi chẳng có trước cũng chẳng có sau.

## Một sợi dây

| | Xưởng bên trái | Xưởng bên phải |
|---|---|---|
| Một chỗ là | một đống phân số | một bó các dãy phân số |
| Đứng trước nghĩa là | nằm gọn trong đống kia | từ lúc nào đó luôn thấp hơn một khoảng cố định |
| Tổng | từng số với từng số | từng số hạng |
| Quy tắc thứ mười hai | đổ vào một đống | chứng minh dài hơn |

Thế là có hai sợi dây, mà các chỗ trên đó trông chẳng giống nhau chút nào. Đống đâu phải là bó. Bà Fenoth có phải chọn không?

Alice đặt hai sợi cạnh nhau, trong đầu thôi, vì dây dài lắm. Vạch $0$ đi với vạch $0$, vạch $1$ đi với vạch $1$. Muốn tổng khớp với tổng thì $1+1$ phải đi với $1+1$, và nửa đi với nửa. Vậy với các phân số, chẳng có gì để chọn.

Còn những chỗ khác? Lấy một chỗ $x$ trên sợi bên trái. Trước nó có những phân số nhất định. Sợi bên phải cũng có đúng những phân số ấy, và ở đó có một chỗ không phân số nào trong đám vượt qua. Sợi bên phải giữ đúng quy tắc thứ mười hai, nên có chỗ đầu tiên như thế. Đó là bạn của $x$. Hai chỗ khác nhau thì có hai người bạn khác nhau, vì giữa chúng luôn có một phân số, đứng trước chỗ này mà không đứng trước chỗ kia. Và trên sợi bên phải không ai phải đứng một mình, vì ta cũng làm được như vậy từ phải sang trái.

![Hình 5. Hai sợi dây đặt cạnh nhau. Phân số đi với phân số, và chúng kéo theo mọi chỗ khác.](figs/05-vi.svg)

Vậy hai sợi dây bất kỳ cùng giữ đúng mười hai quy tắc thì là một sợi, chỉ có tên các vạch là khác. Bạn có thể cộng trên sợi này và đọc kết quả trên sợi kia. Hỏi một số thực *thật ra* làm bằng gì thì câu trả lời cũng như với quân xe. Bằng gỗ hay bằng tiêu đều được. Một con số là những gì nó làm được trên bàn cờ, và mười hai quy tắc đã nói hết những điều ấy.

Ai tính toán cũng thấy tiện. Một chương trình có thể giữ các số dưới dạng dãy, một chứng minh có thể nói bằng lát cắt, mà không ai phải dịch định lý nào cả.

## Con đường đã đi

![Hình 6. Then sắt đi qua cả hai vòng. Với sợi dây nào cũng vậy.](figs/06-vi.svg)

Trời gần tối thì họ thử cả hai sợi. Răng sắt rơi xuống cái vạch có bình phương bằng $2$. Vòng sắt của con đò và vòng sắt của cánh cổng nằm thẳng hàng, và bà Fenoth đẩy then. Then đi qua. Với sợi bên trái then đi qua, và sau một hồi tháo buộc, với sợi bên phải then cũng đi qua. Con đò xưa nay việc gì cũng có quy định, chỉ trừ việc cập bến, thế mà hôm nay đã cập bến.

![Hình 7. Từ hai cách bện đến một sợi dây.](figs/07-vi.svg)

Chẳng ai biết trong dịp như thế thì nên nói gì. Alice bèn đọc lên mấy câu.

::: {.verse}
**Cập bến**

| Đi bằng nửa, bằng phần ba,
| Đi bằng chữ số, tưởng là tới nơi.
| Tới nơi còn hở, trời ơi,
| Một ly, rồi nửa, rồi vơi nửa phần.
| Dây đầy vạch khít thật gần,
| Vẫn còn chỗ hở, mấy lần tìm ra
| Nào ai thấy được đâu mà.
| Tối nay then sắt đi qua nhẹ nhàng.
| Hai người thợ, một sợi ngang,
| Đèn treo đầu bến, đò sang tới bờ.
:::

Oliver là người bước lên bờ sau cùng. Cậu vẫn nghĩ về ông thợ ở xưởng bên phải, người đi mãi mà không có bước cuối, vậy mà chuyến đi của ông lại là một chỗ. "Chúng đến gần mãi, gần mãi," lá thư viết như thế. Viết thì nhanh. Nhưng nói câu ấy ra thì chính xác là ta hứa điều gì?

## Bí mật toán học

> **Lát cắt Dedekind.** Một tập $\alpha$ gồm các số hữu tỉ là một lát cắt nếu (1) nó không rỗng và khác $\mathbb Q$, (2) hễ chứa $p$ thì nó chứa mọi số hữu tỉ $q<p$, và (3) nó không có phần tử lớn nhất. Có thể định nghĩa **số thực** là một lát cắt.
>
> **Thứ tự và tổng.** $\alpha<\beta$ nghĩa là $\alpha$ nằm trong $\beta$ và khác $\beta$. $\alpha+\beta$ là tập mọi số $p+q$ với $p$ thuộc $\alpha$ và $q$ thuộc $\beta$.
>
> **Tính đầy đủ.** Nếu một tập các lát cắt không rỗng và bị chặn trên thì cận trên đúng của nó là hợp của tất cả các lát cắt ấy.
>
> **Dãy Cauchy.** Cũng có thể định nghĩa số thực là một lớp các dãy Cauchy gồm những số hữu tỉ. Hai dãy thuộc cùng một lớp nếu hiệu của chúng dần tới $0$.
>
> **Tính duy nhất.** Nếu $F$ và $G$ là hai trường được sắp thứ tự và đầy đủ, thì có đúng một cách ghép mọi phần tử của $F$ với mọi phần tử của $G$ sao cho tổng, tích và thứ tự được giữ nguyên.

Cách đọc các ký hiệu: $\mathbb Q$ là tập các số hữu tỉ, tức là các phân số. $\alpha$ và $\beta$, đọc là "an-pha" và "bê-ta", chỉ các lát cắt. Hợp của nhiều tập chứa mọi thứ có mặt trong ít nhất một tập.

Một số hữu tỉ $r$ xuất hiện trong các lát cắt dưới dạng $r^*$, tập mọi số hữu tỉ $q<r$. Vậy trong các số mới có một bản sao của các số cũ.

Với tích thì phải để ý đến dấu. Ngay cả khi hai lát cắt đều dương, tập mọi tích $pq$ cũng không dùng được, vì lát cắt nào cũng chứa những số âm rất xa $0$, và hai số như thế có tích rất lớn. Với hai lát cắt dương, ta chỉ nhân các phần tử dương với nhau rồi thêm mọi số hữu tỉ $\le0$. Các trường hợp khác được đưa về trường hợp này. Sau đó còn phải kiểm tra lần lượt mười một quy tắc về tổng, tích và thứ tự. Việc này dài, và ở đây ta chưa làm.

Lát cắt và lớp các dãy là hai chứng minh rằng có một trường được sắp thứ tự và đầy đủ, miễn là đã có các số hữu tỉ. Tính duy nhất nói rằng chọn cách nào cũng như nhau. Vì vậy từ nay ta chỉ viết $\mathbb R$ và chỉ dùng mười hai quy tắc. Mathlib, một bộ sưu tập lớn những kết quả toán học đã được máy tính kiểm tra, xây dựng $\mathbb R$ từ các dãy Cauchy.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh cần nhớ | Dùng để làm gì |
|---|---|---|
| Lát cắt Dedekind | Một đống gồm mọi phân số ở phía trước | Làm ra một số từ những gì đang có |
| Không có phân số cuối cùng | Mỗi người khách một tờ hóa đơn | Một chỗ, một đống |
| $\sup$ là hợp | Đổ mọi đống vào một | Chứng minh quy tắc thứ mười hai |
| Dãy Cauchy | Một dãy có các số hạng đến gần nhau | Nói về đích khi chưa có đích |
| Chỉ có một $\mathbb R$ | Cối xay tiêu làm quân xe | Dùng quy tắc mà quên chuyện sợi |

## Thử nghĩ xem

1. Tập mọi số hữu tỉ $q$ có $q^2<2$ có phải là lát cắt không? Nếu không thì sai quy tắc nào?
2. Đổ các đống của $1-\frac1n$, với $n=1,2,3$ và tiếp tục như thế, vào một đống. Ta được lát cắt nào? Số $1$ có ở trong đó không?
3. Dãy $0{,}9$; $0{,}99$; $0{,}999$ và dãy $1$; $1$; $1$ có thuộc cùng một bó không?

::: {.answers}
**Lời giải.** 1. Không. Sai quy tắc 2: $0$ ở trong tập, còn $-2$ thì không, dù nó đứng trước. Vì vậy đống của $\sqrt2$ lấy thêm mọi $q\le0$. 2. Đó là lát cắt của $1$. Mỗi $q<1$ đều bé hơn $1-\frac1n$ với một số $n$ đủ lớn nào đó, nên có mặt trong một đống. Số $1$ không ở đống nào, nên cũng không ở trong hợp. 3. Có. Các hiệu là $0{,}1$; $0{,}01$; $0{,}001$ và tiếp tục như thế, chúng dần về $0$. Vậy cả hai dãy đều là số $1$.
:::

## Ghi chú lịch sử

**Một ý tưởng có ghi ngày.** Mùa thu năm 1858, Richard Dedekind bắt đầu dạy ở trường Polytechnikum tại Zürich. Lần đầu tiên ông phải dạy giải tích, và ông nghĩ xem nên dạy thế nào. Về sau ông kể rằng ý tưởng về lát cắt đến với ông ngày 24 tháng 11 năm 1858: mỗi số thực chia các phân số thành phần bé hơn nó và phần lớn hơn nó, vậy có thể lấy chính cách chia ấy làm con số. Mãi đến năm 1872 ông mới công bố, khi thấy những người khác sắp cho in cách làm của họ. Cách dùng dãy thì đã xuất hiện năm 1869, trong một bài báo của Charles Méray. Nếu một dãy phân số không khép lại quanh một phân số nào, ông gán cho nó một "giới hạn giả tưởng". Từ đó hai xưởng là láng giềng của nhau.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Richard Dedekind" và "The real numbers: Stevin to Hilbert", MacTutor History of Mathematics Archive.*
